import { isAuthed } from '../../../lib/auth.js';
import { oauthClient } from '../../../lib/google.js';

export const prerender = false;

const page = (title, body) => `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>${title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { margin:0; background:#14110d; color:#f5f1ea; font:16px/1.6 ui-sans-serif, system-ui, sans-serif;
         display:grid; place-items:center; min-height:100vh; padding:24px; }
  .box { max-width:640px; width:100%; }
  h1 { font-size:1.4rem; margin:0 0 1rem; }
  code { display:block; word-break:break-all; background:#1f1a14; border:1px solid #3a332b;
         padding:16px; margin:16px 0; font-size:13px; color:#d4af37; }
  p { color:#a9a197; }
  a { color:#d4af37; }
</style></head><body><div class="box">${body}</div></body></html>`;

/**
 * Step two. The refresh token is shown once and deliberately not stored:
 * putting it in the environment means there is no secret sitting in a file
 * or a database for anyone to find.
 */
export async function GET({ cookies, url }) {
  const html = (t, b) => new Response(page(t, b), {
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' },
  });

  if (!isAuthed(cookies)) return html('Not signed in', '<h1>Sign in first</h1><p><a href="/admin">Go to admin</a></p>');

  const error = url.searchParams.get('error');
  if (error) return html('Refused', `<h1>Google refused</h1><p>${error}</p>`);

  const code = url.searchParams.get('code');
  if (!code) return html('No code', '<h1>No authorisation code</h1><p><a href="/api/google/auth">Try again</a></p>');

  try {
    const client = oauthClient(new URL('/api/google/callback', url.origin).href);
    const { tokens } = await client.getToken(code);

    if (!tokens.refresh_token) {
      return html(
        'No refresh token',
        `<h1>Google did not send a refresh token</h1>
         <p>That happens when this account has already granted access. Remove
         MD Writers at
         <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a>
         and <a href="/api/google/auth">run it again</a>.</p>`
      );
    }

    return html(
      'Refresh token',
      `<h1>Copy this into GOOGLE_REFRESH_TOKEN</h1>
       <code>${tokens.refresh_token}</code>
       <p>Set it in your Vercel project environment variables and in your local
       <code style="display:inline;padding:2px 6px">.env</code>, then redeploy.
       This page will not show it again.</p>
       <p><a href="/admin/deliver">Back to the admin</a></p>`
    );
  } catch (err) {
    return html('Failed', `<h1>Token exchange failed</h1><p>${err.message}</p>`);
  }
}
