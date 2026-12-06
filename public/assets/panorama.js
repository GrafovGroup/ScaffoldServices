'use strict';

const panoramaMast = document.querySelector('.panorama-home .mast');
function updatePanoramaMast() {
  panoramaMast.classList.toggle('is-scrolled', window.scrollY > 12);
}
updatePanoramaMast();
window.addEventListener('scroll', updatePanoramaMast, { passive: true });
window.addEventListener('pageshow', updatePanoramaMast);
