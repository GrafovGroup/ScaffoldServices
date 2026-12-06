(() => {
  const finder = document.getElementById("local-examples");
  if (!finder) return;

  const city = finder.querySelector("#example-city");
  const type = finder.querySelector("#example-package");
  const count = finder.querySelector("#example-count");
  const reset = finder.querySelector("#example-reset");
  const empty = finder.querySelector("#example-empty");
  const groups = finder.querySelectorAll("[data-example-group]");
  const french = document.documentElement.lang.startsWith("fr");

  function filterExamples() {
    const active = Boolean(city.value || type.value);
    let total = 0;
    for (const group of groups) {
      const matchesType = !type.value || type.value === group.dataset.exampleGroup;
      let groupCount = 0;
      for (const row of group.querySelectorAll("[data-example-city]")) {
        row.hidden = !matchesType || Boolean(city.value && city.value !== row.dataset.exampleCity);
        if (!row.hidden) groupCount++;
      }
      group.hidden = groupCount === 0;
      group.open = active && groupCount > 0;
      total += groupCount;
    }
    if (french) {
      count.textContent = total === 0 ? "Aucun exemple trouvé." : total + (total === 1 ? " exemple" : " exemples");
    } else {
      count.textContent = total === 0 ? "No examples found." : total + (total === 1 ? " example" : " examples");
    }
    reset.hidden = !active;
    empty.hidden = total > 0;
  }

  city.addEventListener("change", filterExamples);
  type.addEventListener("change", filterExamples);
  reset.addEventListener("click", () => {
    city.value = "";
    type.value = "";
    filterExamples();
    city.focus();
  });
  window.addEventListener("pageshow", event => {
    if (!event.persisted) filterExamples();
  });
  filterExamples();
  finder.querySelector(".example-filters").hidden = false;
})();
