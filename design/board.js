if (location.protocol !== 'file:') document.documentElement.classList.add('served');

document.addEventListener('DOMContentLoaded', () => {
  if (location.protocol !== 'file:') {
    for (const link of document.querySelectorAll('.source-link')) {
      link.download = '';
      link.removeAttribute('target');
      link.textContent = 'Download vector';
    }
  }

  const choices = [...document.querySelectorAll('.choice')];
  const studies = [...document.querySelectorAll('.study')];
  if (!studies.length) return;

  function updateView(focusStudy) {
    const chosen = studies.find(study => '#' + study.id === window.location.hash);
    const active = chosen || studies.find(study => study.dataset.current) || studies[0];
    for (const study of studies) {
      study.hidden = study !== active;
      if (study === active) study.dataset.current = 'true';
      else delete study.dataset.current;
    }
    for (const choice of choices) {
      if (choice.hash === '#' + active.id) choice.setAttribute('aria-current', 'true');
      else choice.removeAttribute('aria-current');
    }
    if (chosen && focusStudy) {
      chosen.scrollIntoView({block: 'start'});
      chosen.querySelector('h2').focus({preventScroll: true});
    }
  }
  window.addEventListener('hashchange', () => updateView(true));
  updateView(!!window.location.hash && window.location.hash !== '#overview');
});
