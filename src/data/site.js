/* Single source of truth for contact details and nav.
   The old site had three different WhatsApp numbers and one broken link.
   Nothing should hardcode a number again: import from here. */

export const site = {
  name: 'MD Writers',
  tagline: 'Ghostwriting & Publishing',
  strapline: 'Confidential · Original · On Time',
  description:
    'A Lagos ghostwriting and publishing house. Books written, designed and ' +
    'published for authors, founders and creators, plus the research tools we ' +
    'built for our own titles.',
  url: 'https://mdwriters.vercel.app',
  locale: 'en_NG',

  phone: '2347070335742',
  email: 'creative.mdwriters@gmail.com',
  location: 'Lagos, Nigeria',
};

/** Build a WhatsApp deep link with an optional prefilled message. */
export function wa(message) {
  const base = `https://wa.me/${site.phone}`;
  return message ? `${base}?text=${encodeURIComponent(message)}` : base;
}

export const nav = [
  { label: 'Services', href: '/services' },
  { label: 'Pricing', href: '/pricing' },
  { label: 'Portfolio', href: '/portfolio' },
  { label: 'PubMate', href: '/pubmate' },
  { label: 'Academic', href: '/academic' },
  { label: 'About', href: '/about' },
];

/** Mobile bottom bar. Five max, or the targets get too small. */
export const bottomNav = [
  { label: 'Home', href: '/', icon: 'home' },
  { label: 'Services', href: '/services', icon: 'pen' },
  { label: 'Pricing', href: '/pricing', icon: 'tag' },
  { label: 'Work', href: '/portfolio', icon: 'book' },
  { label: 'Chat', href: wa('Hi MD Writers, I saw your site and want to discuss a project'), icon: 'chat', external: true },
];
