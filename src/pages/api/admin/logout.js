import { clearSession } from '../../../lib/auth.js';

export const prerender = false;

export async function POST({ cookies, redirect }) {
  clearSession(cookies);
  return redirect('/admin', 303);
}
