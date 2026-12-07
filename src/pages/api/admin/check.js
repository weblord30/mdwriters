import { isAuthed, sameOrigin } from '../../../lib/auth.js';
import { authedClient } from '../../../lib/google.js';
import { renderDelivery, subjectFor } from '../../../lib/mail.js';
import { sendMail } from '../../../lib/google.js';
import { site } from '../../../data/site.js';
import { google } from 'googleapis';

export const prerender = false;

const json = (b, s = 200) =>
  new Response(JSON.stringify(b), {
    status: s,
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  });

const has = (name) => Boolean(import.meta.env[name] ?? process.env[name]);

/**
 * Preflight for the Google setup.
 *
 * Reports which variables are present and, when they all are, actually calls
 * Drive and Gmail. A green tick that was never tested against the real API is
 * worth nothing, so this does the round trip.
 */
export async function POST({ request, cookies }) {
  if (!sameOrigin(request)) return json({ error: 'Forbidden' }, 403);
  if (!isAuthed(cookies)) return json({ error: 'Unauthorised' }, 401);

  const form = await request.formData();
  const action = String(form.get('action') || 'check');

  const vars = {
    ADMIN_PASSWORD_HASH: has('ADMIN_PASSWORD_HASH'),
    SESSION_SECRET: has('SESSION_SECRET'),
    GOOGLE_CLIENT_ID: has('GOOGLE_CLIENT_ID'),
    GOOGLE_CLIENT_SECRET: has('GOOGLE_CLIENT_SECRET'),
    GOOGLE_REFRESH_TOKEN: has('GOOGLE_REFRESH_TOKEN'),
  };

  const missing = Object.entries(vars).filter(([, ok]) => !ok).map(([k]) => k);
  if (missing.length) {
    return json({ vars, missing, google: null, ready: false });
  }

  const result = { drive: null, gmail: null, account: null };

  try {
    const auth = authedClient();
    const drive = google.drive({ version: 'v3', auth });
    const about = await drive.about.get({ fields: 'user(emailAddress,displayName),storageQuota(usage,limit)' });
    result.account = about.data.user?.emailAddress || null;
    result.drive = 'ok';

    if (result.account && result.account.toLowerCase() !== site.email.toLowerCase()) {
      // Consenting as the wrong account is the single easiest mistake here,
      // and it fails silently later: mail would go out from a stranger.
      result.drive = `warning: connected as ${result.account}, expected ${site.email}`;
    }
  } catch (err) {
    return json({ vars, missing: [], google: result, ready: false,
                  error: `Drive: ${err?.message || err}` });
  }

  if (action === 'test-email') {
    try {
      const html = renderDelivery({
        CLIENT_NAME: 'Hello',
        CLIENT_EMAIL: site.email,
        PROJECT_TITLE: 'Setup Test',
        FORMAT: 'Test message',
        EXTENT: 'Not a real delivery',
        TIER: 'TEST',
        OPENING_LINE: 'This is the delivery template, sent from the admin to prove the Gmail connection works. If you are reading it in your inbox, the setup is finished and the next one you send will be real.',
        REVISION_TERMS: 'Nothing to revise. This is a test.',
        SIGNOFF_LINE: 'Sent by the setup check.',
        DOWNLOAD_URL: site.url,
        DELIVERABLES: [{ name: 'Nothing Attached', desc: 'A connection test only', size: '' }],
      });
      await sendMail({
        to: site.email,
        from: `MD Writers <${site.email}>`,
        replyTo: site.email,
        subject: subjectFor('Setup Test'),
        html,
      });
      result.gmail = `ok, test sent to ${site.email}`;
    } catch (err) {
      return json({ vars, missing: [], google: result, ready: false,
                    error: `Gmail: ${err?.message || err}` });
    }
  } else {
    result.gmail = 'not tested yet';
  }

  return json({ vars, missing: [], google: result, ready: true });
}
