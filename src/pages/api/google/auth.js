import { isAuthed } from '../../../lib/auth.js';
import { oauthClient, SCOPES } from '../../../lib/google.js';

export const prerender = false;

/**
 * Step one of a one-off consent. Run this once, paste the refresh token it
 * produces into the environment, and never come back here.
 */
export async function GET({ cookies, url, redirect }) {
  if (!isAuthed(cookies)) return redirect('/admin', 303);

  const client = oauthClient(new URL('/api/google/callback', url.origin).href);
  const consentUrl = client.generateAuthUrl({
    access_type: 'offline',
    // Forced, because Google only hands back a refresh token on the first
    // consent unless you ask again explicitly.
    prompt: 'consent',
    scope: SCOPES,
  });

  return redirect(consentUrl, 302);
}
