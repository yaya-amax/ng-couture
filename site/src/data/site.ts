// Every business detail the pages show lives here. Edit this file, not the markup.
export const SITE = {
  name: 'NG Couture',
  tagline: 'Pakistani designer wear, chosen in Houston',
  city: 'Houston, TX',
  phoneDisplay: '(832) 293-8145',
  phoneTel: '+18322938145',
  // Assumes the business number is on WhatsApp — confirm with the client before launch.
  whatsapp: '18322938145',
  instagram: 'https://www.instagram.com/_ng_couture/',
  instagramDm: 'https://ig.me/m/_ng_couture',
  facebook: 'https://www.facebook.com/profile.php?id=61591972745126',
  // Preview mode: shows the "sample prices" ribbon and keeps search engines out.
  preview: true,
};

export const COLLECTIONS = [
  { id: 'formal', label: 'Formal & wedding', blurb: 'Brocade, jamawar, zardozi and gota for weddings, nikkahs and big nights.' },
  { id: 'semi', label: 'Semi-formal', blurb: 'Embroidered sets for dawats, Eid and family gatherings.' },
  { id: 'everyday', label: 'Everyday', blurb: 'Printed and lightly embroidered pieces for weekdays and weekends.' },
] as const;

// Past exhibitions, newest first. Taken from the boutique's own event flyers.
export const EXHIBITIONS = [
  { date: '2026-11-08', label: 'Sun, Nov 8, 2026', event: 'Winter & Wedding Expo', venue: 'Golden Tree Banquet Hall', address: '9151 S Texas 6, Houston, TX 77083' },
  { date: '2026-10-03', label: 'Sat, Oct 3, 2026', event: 'Grand Khushali Exhibition by Global Expo', venue: 'Hilton Garden Inn', address: '722 Bonaventure Way, Houston, TX' },
  { date: '2026-09-13', label: 'Sun, Sep 13, 2026', event: 'Global Expo', venue: 'Houston Marriott Sugar Land', address: '16090 City Walk, Sugar Land, TX 77479' },
];

// Public Facebook recommendations.
export const REVIEWS = [
  { quote: 'They have great selection and quality for desi clothes!', name: 'Shahnila S.' },
  { quote: 'Stuff and stitching are highly satisfying.', name: 'Jabeen J.' },
];

export function waLink(text: string) {
  return `https://wa.me/${SITE.whatsapp}?text=${encodeURIComponent(text)}`;
}

export function url(path = '') {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  return `${base}/${path.replace(/^\//, '')}`;
}

export function img(slug: string, w: number) {
  return url(`img/${slug}-${w}.webp`);
}
