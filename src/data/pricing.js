/* Prices from PRICING.md, locked 6 Dec 2026. Naira, Nigeria tier.
   The International tier lives in PRICING.md and is not live yet. */

export const QUOTE = 'quote';

/** ₦ with thousands separators, or the word for quote-only items. */
export function naira(v) {
  if (v === QUOTE) return 'On request';
  return '₦' + v.toLocaleString('en-NG');
}

export const tiers = {
  standard: {
    name: 'Standard',
    tagline: 'The Book, Done Properly.',
    blurb:
      'Your complete manuscript with its maps and images, cleanly typeset and ' +
      'ready to print. Not a stripped-back version. A real book.',
    includes: [
      'Full Manuscript in Your Voice',
      'Maps and Images Where the Book Calls for Them',
      'Clean, Consistent Typography',
      'Print-Ready and KDP-Ready Files',
      'One Revision Round',
      'Corrections Always Free',
    ],
  },
  premium: {
    name: 'Premium',
    tagline: 'The Book, Designed.',
    blurb:
      'Everything in Standard, then laid out like a book you would pick up in ' +
      'a shop. This is the tier that holds up next to a traditionally ' +
      'published title.',
    includes: [
      'Full-Colour 6 x 9 Interior With Bleed',
      'Custom Cartography Drawn for Your Book',
      'Licensed Photography with a Credits Page',
      'Clickable Contents and a Real Index',
      'Drop Caps, Section Furniture, Considered Spacing',
      'Cover Wrap Built to Your Exact Spine Width',
      'Page-By-Page Visual QA Before Delivery',
      'Two Revision Rounds',
    ],
  },
};

export const books = [
  { group: 'Cookbooks', name: 'Cookbook, 55 Recipes', note: 'Text Only', standard: 8000, premium: 16000 },
  { group: 'Cookbooks', name: 'Cookbook, 55 Recipes', note: 'Image per Recipe', standard: 12000, premium: 24000 },
  { group: 'Cookbooks', name: 'Cookbook, 100 Recipes', note: 'Text Only', standard: 12000, premium: 24000 },
  { group: 'Cookbooks', name: 'Cookbook, 100 Recipes', note: 'Image per Recipe', standard: 18000, premium: 35000 },

  { group: 'Guides', name: 'Travel Guide', note: 'Pictures and Map Included', standard: 10000, premium: 20000 },
  { group: 'Guides', name: 'Product Guide / Manual', note: '', standard: 15000, premium: 28000 },
  { group: 'Guides', name: 'Study Guide', note: '', standard: 25000, premium: 45000 },

  { group: 'Non-Fiction', name: 'Self Help', note: '', standard: 10000, premium: 20000 },
  { group: 'Non-Fiction', name: 'Business / Non-Fiction', note: '', standard: 15000, premium: 28000 },
  { group: 'Non-Fiction', name: 'Medical Book', note: '', standard: 25000, premium: 45000 },
  { group: 'Non-Fiction', name: 'Memoir / Autobiography', note: 'Scoped with You', standard: QUOTE, premium: QUOTE },

  { group: "Children's", name: "Children's Book", note: 'More Words, Fewer Images', standard: 15000, premium: 28000 },
  { group: "Children's", name: "Children's Book", note: 'More Images, Fewer Words', standard: 20000, premium: 38000 },
  { group: "Children's", name: "Children's Book", note: 'Immersive Graphics', standard: 30000, premium: 55000 },
];

export const addons = [
  { name: 'Book Cover Design', price: 5000, note: 'Genre-Matched, Print and Digital' },
  { name: 'Premium Cover Wrap', price: 12000, note: 'Built to Your Exact Spine Width' },
  { name: 'Translation', price: [2000, 4000], note: 'Per Language, by Length' },
  { name: 'Translation, Bulky Title', price: 6000, note: 'Longer Manuscripts' },
  { name: 'Cover for the Translated Edition', price: 3000, note: 'Adapted from the Original' },
  { name: 'Author Photo', price: 3000, note: 'Edited and Sized for Your Listing' },
];

export const publishingSupport = {
  each: 3000,
  bundle: 10000,
  items: [
    'Interior Formatting for KDP',
    'Keywords and Categories',
    'Blurb and Metadata',
    'Upload Assistance',
    'ISBN Handling',
  ],
};

export const services = [
  { name: 'Personal Branding', price: 30000, note: 'Bio, Positioning, Author Presence' },
  { name: 'LinkedIn Package', price: 30000, note: 'Profile Copy and a Starter Content Set' },
  { name: 'Audiobook Script Adaptation', price: 35000, note: 'Paced and Marked up for Narration' },
  { name: 'Online Course / eBook Creation', price: 75000, note: 'Modules, Scripts and Workbook' },
  { name: 'Book Marketing & Launch Strategy', price: QUOTE, note: 'Often Includes a Promo Site, Built with Redye Studio' },
  { name: 'Formatting & Publishing Training', price: QUOTE, note: 'One to One, or a Group Workshop' },
];

export const editing = {
  note: 'Priced by Length. Add 50% for Medical, Academic or Technical Books, Which Need Fact-Checking and Consistent Terminology.',
  rows: [
    { pages: 'Up To 50', polish: 5000, rewrite: 10000 },
    { pages: '51 To 100', polish: 8000, rewrite: 16000 },
    { pages: '101 To 200', polish: 12000, rewrite: 24000 },
    { pages: '200+', polish: 18000, rewrite: 36000 },
  ],
};

export const express = {
  note: 'A Flat Fee by Size, Never a Percentage of a Small Job.',
  rows: [
    { band: 'Under ₦15,000', fee: '+₦1,500' },
    { band: '₦15,000 To ₦30,000', fee: '+₦3,000' },
    { band: '₦30,000 To ₦60,000', fee: '+₦6,000' },
    { band: 'Above ₦60,000', fee: '+10%' },
  ],
};

export const revisions = {
  headline: 'Corrections Are Always Free. Rewrites Are New Work.',
  rows: [
    { what: 'Typos, Small Corrections, Swapped Words', cost: 'Free, Always, No Limit' },
    { what: 'A Full Extra Round Beyond Those Included', cost: '10% Of the Book Price, Minimum ₦1,500' },
    { what: 'New Chapters or Recipes You Did Not Order', cost: 'Quoted as New Work' },
  ],
};

export const bulk = {
  rule: 'Bulk means titles ordered at the same time, from five upward. Mix any book types you like.',
  rows: [
    { titles: '5 To 9', standard: '5%', premium: '5%' },
    { titles: '10 To 19', standard: '10%', premium: '10%' },
    { titles: '20 To 29', standard: '15%', premium: '10%' },
    { titles: '30+', standard: '20%', premium: '10%' },
  ],
  premiumNote:
    'Premium caps at 10% because every page is designed by hand, so the effort per ' +
    'book barely drops with volume.',
};

export const loyalty = {
  headline: 'Bank 2% of Every Order. Spend It on Your Next One.',
  body:
    'Two percent of each completed order goes back to you as credit. Put it ' +
    'toward anything in the next order. Once your credit covers a whole book, ' +
    'that book is free.',
  footnote: 'Credit is valid for one month from delivery.',
};

export const translationVolume = [
  { label: 'First Language', value: 'Full Price' },
  { label: 'Second Language', value: '25% Off' },
  { label: 'Third and Beyond', value: '35% Off' },
];
