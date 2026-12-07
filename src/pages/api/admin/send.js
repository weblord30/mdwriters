import { isAuthed, sameOrigin } from '../../../lib/auth.js';
import { renderDelivery, parseDeliverables, subjectFor } from '../../../lib/mail.js';
import { parseDriveId, driveFileInfo, shareWithReader, sendMail, humanSize } from '../../../lib/google.js';
import { site } from '../../../data/site.js';

export const prerender = false;

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  });

export async function POST({ request, cookies }) {
  if (!sameOrigin(request)) return json({ error: 'Forbidden' }, 403);
  if (!isAuthed(cookies)) return json({ error: 'Unauthorised' }, 401);

  const form = await request.formData();
  const get = (k) => String(form.get(k) || '').trim();

  const clientEmail = get('client_email');
  const driveInput = get('drive_link');
  const projectTitle = get('project_title');

  if (!clientEmail || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(clientEmail)) {
    return json({ error: 'A valid client email address is required.' }, 400);
  }
  if (!driveInput) {
    return json({ error: 'Paste the Google Drive link for the finished work.' }, 400);
  }

  const fileId = parseDriveId(driveInput);
  if (!fileId) {
    return json({ error: 'That does not look like a Drive link or file id.' }, 400);
  }

  const steps = [];

  try {
    // 1. Confirm the file exists and is reachable before promising anything.
    const info = await driveFileInfo(fileId);
    steps.push(`Found "${info.name}" in Drive`);

    // 2. Give the client read access. Granting it twice is harmless, so a
    //    retry after a send failure does not need any special handling.
    await shareWithReader(fileId, clientEmail);
    steps.push(`Shared with ${clientEmail} as viewer`);

    const downloadUrl =
      get('download_url') || info.webViewLink || `https://drive.google.com/open?id=${fileId}`;

    // Fall back to the real file size when no deliverables were itemised.
    let deliverables = parseDeliverables(get('deliverables'));
    if (!deliverables.length) {
      deliverables = [{ name: info.name, desc: info.mimeType || '', size: humanSize(info.size) }];
    }

    const html = renderDelivery({
      CLIENT_NAME: get('client_name') || 'Hello',
      CLIENT_EMAIL: clientEmail,
      PROJECT_TITLE: projectTitle,
      FORMAT: get('format'),
      EXTENT: get('extent'),
      TIER: get('tier'),
      OPENING_LINE: get('opening_line'),
      REVISION_TERMS: get('revision_terms'),
      SIGNOFF_LINE: get('signoff_line'),
      ACCESS_NOTE: get('access_note'),
      DELIVERY_DATE: get('delivery_date'),
      DOWNLOAD_URL: downloadUrl,
      DELIVERABLES: deliverables,
    });

    // 3. Send from the real address, so replies thread normally.
    const from = `MD Writers <${site.email}>`;
    const bcc = get('bcc_self') === 'on' ? site.email : '';

    const sent = await sendMail({
      to: clientEmail,
      from,
      replyTo: site.email,
      bcc,
      subject: get('subject') || subjectFor(projectTitle),
      html,
    });
    steps.push(`Email sent to ${clientEmail}`);
    if (bcc) steps.push('Copy kept in your own inbox');

    return json({ ok: true, steps, messageId: sent.id, link: downloadUrl });
  } catch (err) {
    const reason = err?.errors?.[0]?.message || err?.message || 'Unknown error';
    // Report how far it got, so a half-finished delivery is never a mystery.
    return json({ error: reason, steps }, 500);
  }
}
