import { defineConfig } from 'astro/config';
import vercel from '@astrojs/vercel';

export default defineConfig({
  site: 'https://mdwriters.vercel.app',
  output: 'static',
  adapter: vercel(),
  devToolbar: { enabled: false },
});
