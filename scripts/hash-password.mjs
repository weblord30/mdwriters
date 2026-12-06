/**
 * Turn a password into the value for ADMIN_PASSWORD_HASH.
 *
 *   node scripts/hash-password.mjs "your password here"
 *
 * The plain password is never stored anywhere: only the salted scrypt hash
 * goes into the environment, so a leaked env file does not hand anyone the
 * password itself.
 */
import crypto from 'node:crypto';

const password = process.argv[2];

if (!password) {
  console.error('Usage: node scripts/hash-password.mjs "your password"');
  process.exit(1);
}

if (password.length < 12) {
  console.error(`That is ${password.length} characters. Use at least 12.`);
  process.exit(1);
}

const salt = crypto.randomBytes(16).toString('hex');
const hash = crypto.scryptSync(password, salt, 64).toString('hex');

console.log('\nADMIN_PASSWORD_HASH=' + salt + ':' + hash);
console.log('SESSION_SECRET=' + crypto.randomBytes(32).toString('hex'));
console.log('\nPut both in .env locally and in the Vercel project settings.\n');
