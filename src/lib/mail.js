/**
 * Fill the delivery template.
 *
 * The template is plain HTML with {{TOKEN}} placeholders so it can also be
 * rendered by emails/preview.py, which is how it gets eyeballed in a real
 * client before anything is sent.
 */
import template from '../emails/delivery.html?raw';
import { site } from '../data/site.js';

/** Escape anything that came from a form before it lands inside markup. */
export function esc(value) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

/** Paragraph-aware: blank lines become separate paragraphs, not one wall. */
function prose(value) {
  return esc(value).trim().split(/\n{2,}/).join('<br><br>').replace(/\n/g, '<br>');
}

const ROW = (name, desc, size) => `
<tr>
  <td width="26" valign="top" style="padding:0 0 15px 0;">
    <span class="gold" style="font-family:Georgia,serif; font-size:12px; color:#b8860b;">&#9670;</span>
  </td>
  <td valign="top" style="padding:0 0 15px 0;">
    <div class="t-fg" style="font-family:'Segoe UI',Arial,sans-serif; font-size:13.5px; font-weight:700; color:#1c1917;">${esc(name)}</div>
    <div class="t-mute" style="font-family:'Segoe UI',Arial,sans-serif; font-size:12px; line-height:19px; color:#8c8278; padding-top:3px;">${esc(desc)}</div>
  </td>
  <td valign="top" align="right" style="padding:0 0 15px 0;">
    <span class="t-mute" style="font-family:'Segoe UI',Arial,sans-serif; font-size:11px; color:#9a9086;">${esc(size)}</span>
  </td>
</tr>`;

/**
 * Deliverables arrive from the form as one per line:
 *   Print Interior | PDF, 6 x 9 in with bleed, 148pp | 18.4 MB
 * The second and third parts are optional.
 */
export function parseDeliverables(text) {
  return String(text || '')
    .split('\n')
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => {
      const [name = '', desc = '', size = ''] = line.split('|').map((s) => s.trim());
      return { name, desc, size };
    });
}

export function longDate(d = new Date()) {
  return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
}

/**
 * Prose fields (opening line, revision terms, sign-off) keep their line breaks.
 * Everything else is escaped flat.
 */
const PROSE_FIELDS = new Set(['OPENING_LINE', 'REVISION_TERMS', 'SIGNOFF_LINE', 'ACCESS_NOTE']);

export function renderDelivery(fields) {
  const data = {
    LINK_EXPIRY: 'as long as you need',
    ACCESS_NOTE: 'Signed in as someone else? Switch accounts, or tell me and I will reshare.',
    DELIVERY_DATE: longDate(),
    SENDER_NAME: 'Mustapha Sulaimon',
    SENDER_ROLE: 'Founder',
    WHATSAPP_URL: `https://wa.me/${site.phone}`,
    SITE_URL: site.url,
    REPLY_EMAIL: site.email,
    YEAR: String(new Date().getFullYear()),
    ...fields,
  };

  const rows = (data.DELIVERABLES || [])
    .map((d) => ROW(d.name, d.desc, d.size))
    .join('');

  let html = template.replace(/\{\{DELIVERABLES_ROWS\}\}/g, rows);

  for (const [key, value] of Object.entries(data)) {
    if (key === 'DELIVERABLES') continue;
    const safe = PROSE_FIELDS.has(key) ? prose(value) : esc(value);
    html = html.replaceAll(`{{${key}}}`, safe);
  }

  // Anything left unfilled would ship as a literal {{TOKEN}}. Blank it.
  return html.replace(/\{\{[A-Z_]+\}\}/g, '');
}

export function subjectFor(title) {
  const t = String(title || '').trim();
  return t ? `Your manuscript is ready: ${t}` : 'Your manuscript is ready';
}
