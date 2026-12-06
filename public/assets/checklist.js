const printButton = document.querySelector("#visit-print, [data-print-sheet]");
if (printButton) {
  printButton.hidden = false;
  printButton.addEventListener("click", () => window.print());
}
