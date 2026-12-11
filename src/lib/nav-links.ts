export const navLinks = [
  { href: '/', label: 'Home' },
  { href: '/about', label: 'About' },
  { href: '/showcase', label: 'Showcase' },
  { href: '/blog', label: 'Blog' },
];

// One CV per theme, same content. Links carry `data-cv`; the script in Layout.astro
// points them at the file for the current theme. Keep these paths in sync with it.
export const cvHrefs = { dark: '/cv-dark.pdf', light: '/cv-light.pdf' } as const;
// What the link points to before that script runs (and without JS).
export const cvHref = cvHrefs.dark;
export const cvFilename = 'Gabriel-Paiva-CV.pdf';

export function isCurrent(href: string, current: string) {
  const path = current.length > 1 ? current.replace(/\/$/, '') : current;
  return href === '/' ? path === '/' : path === href || path.startsWith(href + '/');
}
