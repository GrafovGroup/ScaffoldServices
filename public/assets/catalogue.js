(() => {
  const catalogue = document.querySelector("[data-catalogue]");
  if (!catalogue) return;

  const search = catalogue.querySelector("#scope-search");
  const category = catalogue.querySelector("#scope-category");
  const count = catalogue.querySelector("#scope-count");
  const reset = catalogue.querySelector("#scope-reset");
  const french = document.documentElement.lang.startsWith("fr");
  const normalize = value => value.normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();

  const groups = Array.from(catalogue.querySelectorAll(".scope-group"), section => ({
    section,
    options: Array.from(section.querySelectorAll(".scope-option"), card => ({
      card,
      terms: normalize([card.querySelector("h3").textContent, card.querySelector("p").textContent,
        card.dataset.searchTerms].join(" "))
    }))
  }));

  function filterPackages() {
    const words = normalize(search.value).split(" ").filter(Boolean);
    let matches = 0;
    for (const {section, options} of groups) {
      const inCategory = !category.value || category.value === section.id;
      let visible = 0;
      for (const {card, terms} of options) {
        card.hidden = !(inCategory && words.every(word => terms.includes(word)));
        if (!card.hidden) visible++;
      }
      section.hidden = visible === 0;
      matches += visible;
    }
    if (matches === 0) {
      count.textContent = french ? "Aucun forfait trouvé. Essayez un autre mot ou effacez les filtres."
        : "No packages found. Try another word or clear the filters.";
    } else {
      count.textContent = french ? matches + (matches === 1 ? " forfait" : " forfaits")
        : matches + (matches === 1 ? " package" : " packages");
    }
    reset.hidden = !search.value && !category.value;
  }

  search.addEventListener("input", filterPackages);
  category.addEventListener("change", filterPackages);
  reset.addEventListener("click", () => {
    search.value = "";
    category.value = "";
    filterPackages();
    search.focus();
  });
  window.addEventListener("pageshow", filterPackages);
  filterPackages();
  catalogue.querySelector(".scope-jump").hidden = true;
  catalogue.querySelector(".scope-finder").hidden = false;
})();
