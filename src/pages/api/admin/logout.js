import { clearSession, sameOrigin } from '../../../lib/auth.js';

export const prerender = false;

export async function POST({ request, cookies, redirect }) {
  if (!sameOrigin(request)) return new Response('Forbidden', { status: 403 });
  clearSession(cookies);
  return redirect('/admin', 303);
}
