import { isAuthed, sameOrigin } from '../../../lib/auth.js';
import { renderDelivery, parseDeliverables } from '../../../lib/mail.js';

export const prerender = false;

/**
 * Renders the email exactly as it will be sent, for the live preview pane.
 * Nothing is sent and nothing is shared from here.
 */
export async function POST({ request, cookies }) {
  if (!sameOrigin(request)) return new Response('Forbidden', { status: 403 });
  if (!isAuthed(cookies)) return new Response('Unauthorised', { status: 401 });

  const form = await request.formData();
  const get = (k) => form.get(k) || '';

  const html = renderDelivery({
    CLIENT_NAME: get('client_name') || 'Dear Client',
    CLIENT_EMAIL: get('client_email') || 'client@example.com',
    PROJECT_TITLE: get('project_title') || 'Your Book',
    FORMAT: get('format'),
    EXTENT: get('extent'),
    TIER: get('tier'),
    OPENING_LINE: get('opening_line'),
    REVISION_TERMS: get('revision_terms'),
    SIGNOFF_LINE: get('signoff_line'),
    ACCESS_NOTE: get('access_note'),
    DOWNLOAD_URL: get('download_url') || '#',
    DELIVERY_DATE: get('delivery_date'),
    DELIVERABLES: parseDeliverables(get('deliverables')),
  });

  return new Response(html, {
    headers: {
      'Content-Type': 'text/html; charset=utf-8',
      // The preview is a snapshot of unsent client copy. Never cache it.
      'Cache-Control': 'no-store',
    },
  });
}
