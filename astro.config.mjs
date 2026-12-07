import { defineConfig } from 'astro/config';
import vercel from '@astrojs/vercel';

export default defineConfig({
  site: 'https://mdwriters.vercel.app',
  output: 'static',
  adapter: vercel(),
  devToolbar: { enabled: false },
  // Astro's built-in CSRF check compares the request Origin against the host it
  // sees. Behind Vercel's proxy that host is the internal deployment domain, not
  // mdwriters.vercel.app, so it rejects every real form POST ("Cross-site POST
  // form submissions are forbidden"). We turn it off and do our own Origin
  // allowlist in src/lib/auth.js (sameOrigin), backed by the sameSite:lax cookie.
  security: { checkOrigin: false },
});
