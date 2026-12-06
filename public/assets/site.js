'use strict';
document.documentElement.classList.add('enhanced');
const toggle = document.querySelector('.menu-toggle');
const nav = document.getElementById('site-navigation');
function closeMenu(restoreFocus = false) {
  nav.classList.remove('open');
  toggle.setAttribute('aria-expanded', 'false');
  if (restoreFocus) toggle.focus();
}
toggle.addEventListener('click', () => {
  const opened = nav.classList.toggle('open');
  toggle.setAttribute('aria-expanded', String(opened));
  if (opened) nav.querySelector('a').focus();
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) closeMenu(true);
});
document.addEventListener('click', event => {
  if (!event.target.closest('.mast') || event.target.closest('.site-nav a')) closeMenu();
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('.mast')) closeMenu();
});
const narrowHeader = window.matchMedia(toggle.closest('.home-mast') ? '(max-width:52rem)' : '(max-width:65rem)');
narrowHeader.addEventListener('change', () => closeMenu());
// Carry public city slugs across package, quote and translated pages.
const cityScope = document.querySelector('[data-city-options]');
if (cityScope) {
  const municipalities = new Set(cityScope.dataset.cityOptions.split(' '));
  const links = Array.from(document.links)
    .filter(link => link.origin === location.origin && (link.hasAttribute('data-locale-switch') ||
      link.hash.startsWith('#city=') || link.pathname === cityScope.dataset.cityQuotePath))
    .map(link => ({link, href: link.getAttribute('href')}));
  function applyMunicipality() {
    if (location.hash === '#main') return; // The keyboard skip link stays on this page.
    const selected = new URLSearchParams(location.hash.slice(1)).get('city');
    for (const {link, href} of links) {
      if (municipalities.has(selected)) {
        const target = new URL(href, location.href);
        target.hash = new URLSearchParams({city: selected}).toString();
        link.setAttribute('href', target.pathname + target.search + target.hash);
      } else {
        link.setAttribute('href', href);
      }
    }
  }
  applyMunicipality();
  window.addEventListener('hashchange', applyMunicipality);
}
const areaForm = document.querySelector('.area-form');
document.addEventListener('click', event => {
  const cityLink = event.target.closest('a[data-quote-city]');
  if (!cityLink || event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  try {
    sessionStorage.setItem('scaffold.quote.location', cityLink.dataset.quoteCity);
  } catch { /* The quote form can also accept a location directly. */ }
});
if (areaForm) {
  areaForm.addEventListener('submit', event => {
    event.preventDefault();
    const input = document.getElementById('project-location');
    if (!input.value.trim()) { input.value = ''; input.reportValidity(); return; }
    try { sessionStorage.setItem('scaffold.quote.location', input.value.trim()); } catch { /* The quote form also accepts the location directly. */ }
    window.location.assign(areaForm.dataset.quotePath);
  });
}
