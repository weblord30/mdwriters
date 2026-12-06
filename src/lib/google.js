/**
 * One Google OAuth client covering both Drive and Gmail on
 * creative.mdwriters@gmail.com.
 *
 * Drive  — share an already-uploaded file with the client's own address, so
 *          only they can open it. No upload happens here: files go up through
 *          Drive as they always have, which keeps us clear of the 4.5 MB
 *          serverless body limit and means a 200 MB manuscript is no problem.
 * Gmail  — send the delivery email from the real address, so replies land in
 *          the normal inbox and the thread looks like every other one.
 *
 * The refresh token is obtained once (see /api/google/auth) and then lives in
 * the environment. There is no token store and nothing to keep in sync.
 */
import { google } from 'googleapis';
import { env } from './auth.js';

export const SCOPES = [
  'https://www.googleapis.com/auth/drive',
  'https://www.googleapis.com/auth/gmail.send',
];

export function oauthClient(redirectUri) {
  return new google.auth.OAuth2(
    env('GOOGLE_CLIENT_ID'),
    env('GOOGLE_CLIENT_SECRET'),
    redirectUri
  );
}

/** A client already authorised with the stored refresh token. */
export function authedClient() {
  const c = new google.auth.OAuth2(env('GOOGLE_CLIENT_ID'), env('GOOGLE_CLIENT_SECRET'));
  c.setCredentials({ refresh_token: env('GOOGLE_REFRESH_TOKEN') });
  return c;
}

/**
 * Pull a Drive file id out of whatever the user pasted: a full /file/d/ link,
 * an ?id= link, an /open?id= link, or the bare id itself.
 */
export function parseDriveId(input) {
  const s = String(input || '').trim();
  if (!s) return null;
  const patterns = [
    /\/file\/d\/([a-zA-Z0-9_-]{10,})/,
    /\/folders\/([a-zA-Z0-9_-]{10,})/,
    /[?&]id=([a-zA-Z0-9_-]{10,})/,
    /\/d\/([a-zA-Z0-9_-]{10,})/,
  ];
  for (const p of patterns) {
    const m = s.match(p);
    if (m) return m[1];
  }
  if (/^[a-zA-Z0-9_-]{20,}$/.test(s)) return s;
  return null;
}

export function humanSize(bytes) {
  const n = Number(bytes);
  if (!n) return '';
  const units = ['B', 'KB', 'MB', 'GB'];
  let i = 0;
  let v = n;
  while (v >= 1024 && i < units.length - 1) {
    v /= 1024;
    i += 1;
  }
  return `${v >= 10 || i === 0 ? Math.round(v) : v.toFixed(1)} ${units[i]}`;
}

/** Metadata for a Drive file or folder. */
export async function driveFileInfo(fileId) {
  const drive = google.drive({ version: 'v3', auth: authedClient() });
  const { data } = await drive.files.get({
    fileId,
    fields: 'id,name,size,mimeType,webViewLink',
    supportsAllDrives: true,
  });
  return data;
}

/**
 * Give one email address read access.
 *
 * sendNotificationEmail is false on purpose: Google's own notification is ugly
 * and would arrive before ours. The client should meet the branded email first.
 */
export async function shareWithReader(fileId, email) {
  const drive = google.drive({ version: 'v3', auth: authedClient() });
  await drive.permissions.create({
    fileId,
    sendNotificationEmail: false,
    supportsAllDrives: true,
    requestBody: { role: 'reader', type: 'user', emailAddress: email },
  });
}

/** RFC 2822 message, base64url encoded the way the Gmail API wants it. */
function buildRaw({ to, from, replyTo, subject, html, bcc }) {
  const boundary = `mdw_${Math.random().toString(36).slice(2)}`;
  const headers = [
    `From: ${from}`,
    `To: ${to}`,
    replyTo ? `Reply-To: ${replyTo}` : null,
    bcc ? `Bcc: ${bcc}` : null,
    `Subject: =?UTF-8?B?${Buffer.from(subject, 'utf8').toString('base64')}?=`,
    'MIME-Version: 1.0',
    `Content-Type: multipart/alternative; boundary="${boundary}"`,
  ].filter(Boolean);

  // A plain-text part is not decoration: without one, several filters score the
  // message as suspicious and some clients show nothing at all.
  const text = html
    .replace(/<style[\s\S]*?<\/style>/gi, '')
    .replace(/<!--[\s\S]*?-->/g, '')
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(/<\/(p|tr|div|h[1-6])>/gi, '\n\n')
    .replace(/<[^>]+>/g, '')
    .replace(/&nbsp;/g, ' ')
    .replace(/&amp;/g, '&')
    .replace(/&#8358;/g, '₦')
    .replace(/\n{3,}/g, '\n\n')
    .trim();

  const body = [
    `--${boundary}`,
    'Content-Type: text/plain; charset="UTF-8"',
    'Content-Transfer-Encoding: base64',
    '',
    Buffer.from(text, 'utf8').toString('base64'),
    `--${boundary}`,
    'Content-Type: text/html; charset="UTF-8"',
    'Content-Transfer-Encoding: base64',
    '',
    Buffer.from(html, 'utf8').toString('base64'),
    `--${boundary}--`,
    '',
  ];

  return Buffer.from(`${headers.join('\r\n')}\r\n\r\n${body.join('\r\n')}`, 'utf8')
    .toString('base64')
    .replace(/\+/g, '-')
    .replace(/\//g, '_')
    .replace(/=+$/, '');
}

export async function sendMail(opts) {
  const gmail = google.gmail({ version: 'v1', auth: authedClient() });
  const { data } = await gmail.users.messages.send({
    userId: 'me',
    requestBody: { raw: buildRaw(opts) },
  });
  return data;
}
