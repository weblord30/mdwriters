import { checkPassword, setSession, clearSession, sameOrigin } from '../../../lib/auth.js';

export const prerender = false;

/** Crude but effective: slow every attempt down so guessing is not worth it. */
const DELAY_MS = 600;

export async function POST({ request, cookies, redirect }) {
  if (!sameOrigin(request)) return new Response('Forbidden', { status: 403 });

  const form = await request.formData();
  const password = form.get('password');

  await new Promise((r) => setTimeout(r, DELAY_MS));

  let ok = false;
  try {
    ok = checkPassword(password);
  } catch (err) {
    // A missing ADMIN_PASSWORD_HASH must not read as a wrong password.
    return redirect('/admin?e=config', 303);
  }

  if (!ok) {
    clearSession(cookies);
    return redirect('/admin?e=1', 303);
  }

  setSession(cookies);
  return redirect('/admin/deliver', 303);
}
