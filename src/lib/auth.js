/**
 * Admin session handling.
 *
 * One password, stored only as a scrypt hash in the environment. The session
 * is a signed cookie holding an expiry, so there is nothing to look up and no
 * database to keep. Signing uses SESSION_SECRET; change it and every session
 * dies immediately, which is the fastest way to lock everyone out.
 */
import crypto from 'node:crypto';

const COOKIE = 'mdw_admin';
const MAX_AGE = 60 * 60 * 12; // 12 hours

function env(name) {
  const v = import.meta.env[name] ?? process.env[name];
  if (!v) throw new Error(`Missing environment variable: ${name}`);
  return v;
}

/** scrypt, returned as `salt:hash` hex. Used by scripts/hash-password.mjs. */
export function hashPassword(password, salt = crypto.randomBytes(16).toString('hex')) {
  const hash = crypto.scryptSync(password, salt, 64).toString('hex');
  return `${salt}:${hash}`;
}

export function verifyPassword(password, stored) {
  const [salt, hash] = String(stored).split(':');
  if (!salt || !hash) return false;
  const candidate = crypto.scryptSync(password, salt, 64);
  const expected = Buffer.from(hash, 'hex');
  // Lengths must match before timingSafeEqual, which throws otherwise.
  if (candidate.length !== expected.length) return false;
  return crypto.timingSafeEqual(candidate, expected);
}

function sign(value) {
  return crypto.createHmac('sha256', env('SESSION_SECRET')).update(value).digest('hex');
}

export function createSession() {
  const expires = Date.now() + MAX_AGE * 1000;
  const payload = String(expires);
  return `${payload}.${sign(payload)}`;
}

export function isValidSession(token) {
  if (!token) return false;
  const i = token.lastIndexOf('.');
  if (i < 1) return false;
  const payload = token.slice(0, i);
  const sig = token.slice(i + 1);
  const expected = sign(payload);
  if (sig.length !== expected.length) return false;
  if (!crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expected))) return false;
  return Number(payload) > Date.now();
}

/** True when the request carries a valid admin session. */
export function isAuthed(cookies) {
  return isValidSession(cookies.get(COOKIE)?.value);
}

export function setSession(cookies) {
  cookies.set(COOKIE, createSession(), {
    httpOnly: true,
    secure: import.meta.env.PROD,
    sameSite: 'lax',
    path: '/',
    maxAge: MAX_AGE,
  });
}

export function clearSession(cookies) {
  cookies.delete(COOKIE, { path: '/' });
}

export function checkPassword(password) {
  return verifyPassword(password, env('ADMIN_PASSWORD_HASH'));
}

/**
 * Our own CSRF guard, replacing Astro's built-in checkOrigin (disabled in
 * astro.config because it misreads the host behind Vercel's proxy and rejects
 * every real POST). A browser always sends Origin on a cross-site form POST, so
 * allowlisting our own origins blocks forged requests. A missing Origin (curl,
 * same-origin navigations on some setups) is allowed; the sameSite:lax session
 * cookie is the second line of defence on the authed routes.
 */
const ALLOWED_ORIGINS = new Set([
  'https://mdwriters.vercel.app',
  'http://localhost:4321',
  'http://127.0.0.1:4321',
]);

export function sameOrigin(request) {
  const origin = request.headers.get('origin');
  if (!origin) return true;
  return ALLOWED_ORIGINS.has(origin);
}

export { COOKIE, env };
