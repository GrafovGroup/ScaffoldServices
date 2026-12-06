(() => {
  "use strict";
  const form = document.getElementById("quote-form");
  if (!form) return;
  const locale = form.dataset.locale;
  const live = form.dataset.transport === "formspree" || new URL(form.action).origin === "https://formspree.io";
  const transport = live ? "formspree" : "preview";
  const t = (en, fr) => locale === "fr" ? fr : en;
  const input = name => form.elements.namedItem(name);
  const submit = document.getElementById("q-submit");
  const alertBox = document.getElementById("q-alert");
  const photoStatus = document.getElementById("q-photo-status");
  const progress = document.getElementById("q-progress");
  const draftKey = "scaffold.quote.switch";
  const locationKey = "scaffold.quote.location";
  const photos = [];
  const photoInput = input("photos");
  const fieldNames = ["name", "email", "phone", "company", "location", "scope", "access",
    "service", "package", "preferred_language", "start_window", "target_date", "duration", "height", "height_unit"];
  let requestId = live ? "" : crypto.randomUUID();
  let busy = false;
  let acceptedReference = null;

  // City guide links carry public slugs. Addresses typed into the form stay private.
  const cityLocations = JSON.parse(form.dataset.cityLocations || "{}");
  const requestedCity = new URLSearchParams(location.hash.slice(1)).get("city");
  const citySlug = Object.hasOwn(cityLocations, requestedCity) ? requestedCity : "";
  let locationEdited = false;
  if (citySlug) input("location").value = cityLocations[citySlug];
  const params = new URLSearchParams(location.search);
  const service = params.get("service");
  if (["exterior", "interior"].includes(service)) input("service").value = service;
  const packages = input("package");
  const requestedPackage = Array.from(packages.options).find(option => option.value && option.value === params.get("package"));
  if (requestedPackage && (!input("service").value || input("service").value === requestedPackage.dataset.service)) {
    packages.value = requestedPackage.value;
    input("service").value = requestedPackage.dataset.service;
  }
  if (citySlug) {
    for (const link of document.querySelectorAll("a[data-locale-switch]")) {
      const target = new URL(link.href);
      target.hash = new URLSearchParams({city: citySlug}).toString();
      if (packages.value) target.searchParams.set("package", packages.value);
      if (input("service").value) target.searchParams.set("service", input("service").value);
      link.href = target.href;
    }
  }
  try {
    const saved = sessionStorage.getItem(draftKey);
    sessionStorage.removeItem(draftKey);
    if (saved) {
      const draft = JSON.parse(saved);
      if ((draft.transport || "preview") === transport && (draft.citySlug || "") === citySlug &&
          draft.locale !== locale && Date.now() - draft.time < 120000) {
        if (draft.accepted || draft.reference) showReceipt(draft.reference || "");
        for (const name of fieldNames) input(name).value = draft.fields?.[name] || "";
        // The guide's default has a local name in each language. Preserve every manual edit.
        if (citySlug && draft.useGuideLocation) input("location").value = cityLocations[citySlug];
        locationEdited = !draft.useGuideLocation;
        if (/^[a-f0-9-]{36}$/.test(draft.requestId)) requestId = draft.requestId;
        if (draft.optionalOpen) form.querySelector("details").open = true;
        if (draft.hadPhotos && photoStatus) photoStatus.textContent = t(
          "Choose your photos again in this language.", "Sélectionnez de nouveau vos photos dans cette langue.");
      }
    }
    const area = sessionStorage.getItem(locationKey);
    sessionStorage.removeItem(locationKey);
    if (area && !citySlug) input("location").value = area;
  } catch { /* All fields also accept manual entry. */ }

  function filterPackages() {
    const selectedService = input("service").value;
    for (const option of packages.options) {
      const unavailable = Boolean(option.value && selectedService && option.dataset.service !== selectedService);
      if (unavailable && option.selected) packages.value = "";
      option.hidden = option.disabled = unavailable;
    }
  }
  filterPackages();
  input("service").addEventListener("change", filterPackages);
  packages.addEventListener("change", () => {
    if (packages.value) input("service").value = packages.selectedOptions[0].dataset.service;
    filterPackages();
  });

  function focusAlert(message) {
    alertBox.textContent = message;
    alertBox.hidden = false;
    alertBox.focus();
  }
  function fieldError(name, message) {
    const error = document.getElementById("q-error-" + name);
    if (!error || !input(name)) return false;
    error.textContent = message;
    error.hidden = false;
    input(name).setAttribute("aria-invalid", "true");
    return true;
  }
  function clearError(name) {
    const error = document.getElementById("q-error-" + name);
    if (error) {
      input(name).removeAttribute("aria-invalid");
      error.hidden = true;
    }
  }
  form.addEventListener("input", event => {
    if (event.target.name === "location") locationEdited = true;
    clearError(event.target.name);
    if (["email", "phone"].includes(event.target.name)) {
      clearError("email");
      clearError("phone");
    }
  });

  document.addEventListener("click", event => {
    const link = event.target.closest("a[href]");
    if (!link || link.origin !== location.origin || event.defaultPrevented ||
        event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    // A same-page jump should leave the city fragment available for a refresh or a shared link.
    if (citySlug && link.getAttribute("href") === "#main") {
      event.preventDefault();
      const main = document.getElementById("main");
      main.focus({preventScroll: true});
      main.scrollIntoView();
      return;
    }
    const targetLocale = link.hreflang || link.dataset.localeSwitch || "";
    const other = locale === "en" ? "fr" : "en";
    if (link.hasAttribute("data-locale-switch") && targetLocale.toLowerCase().startsWith(locale)) {
      event.preventDefault();
      return;
    }
    if (!targetLocale.toLowerCase().startsWith(other) &&
        !link.matches("[data-locale-switch], [data-lang-switch]") &&
        !((link.pathname === "/quote/" || link.pathname === "/fr/soumission/") && link.pathname !== location.pathname)) return;
    if (busy) {
      event.preventDefault();
      return;
    }
    const fields = Object.fromEntries(fieldNames.map(name => [name, input(name).value]));
    try {
      const useGuideLocation = Boolean(citySlug) && !locationEdited && fields.location === cityLocations[citySlug];
      const transfer = acceptedReference !== null ? {accepted: true, reference: acceptedReference} : {fields, requestId, useGuideLocation,
        optionalOpen: form.querySelector("details").open, hadPhotos: photos.length > 0};
      sessionStorage.setItem(draftKey, JSON.stringify({...transfer, transport, locale, citySlug, time: Date.now()}));
    } catch {
      if (!Object.values(fields).some((v, i) => fieldNames[i] !== "height_unit" && v)) return;
      const message = t("Your browser cannot keep these fields when switching languages. Continue and re-enter them?",
        "Votre navigateur ne peut pas conserver les champs pendant le changement de langue. Voulez-vous continuer et les saisir de nouveau?");
      if (!window.confirm(message)) event.preventDefault();
    }
  });

  function showFiles() {
    const list = document.getElementById("q-files");
    list.replaceChildren();
    for (const [index, file] of photos.entries()) {
      const row = document.createElement("li");
      const name = document.createElement("span");
      name.textContent = file.name;
      const remove = document.createElement("button");
      remove.type = "button";
      remove.textContent = t("Remove", "Retirer");
      remove.setAttribute("aria-label", remove.textContent + " " + file.name);
      remove.addEventListener("click", () => {
        photos.splice(index, 1);
        clearError("photos");
        showFiles();
        input("photos").focus();
      });
      row.append(name, remove);
      list.append(row);
    }
    photoStatus.textContent = photos.length ? t("Photos selected: ", "Photos sélectionnées : ") + photos.length : "";
  }
  photoInput?.addEventListener("change", () => {
    const added = Array.from(photoInput.files);
    photoInput.value = "";
    let message = "";
    if (added.length + photos.length > 3) {
      message = t("Choose up to 3 photos in total.", "Choisissez un maximum de 3 photos au total.");
    } else if (added.some(file => !file.size || file.size > 5 * 1024 * 1024)) {
      message = t("Each photo must be between 1 byte and 5 MiB. Choose a smaller copy or continue without it.",
        "Chaque photo doit peser entre 1 octet et 5 Mio. Choisissez une version plus petite ou continuez sans cette photo.");
    } else if (added.some(file => file.type && file.type !== "application/octet-stream"
      ? !/^image\/(jpeg|png|hei[cf])$/i.test(file.type) : !/\.(jpe?g|png|hei[cf])$/i.test(file.name))) {
      message = t("Choose a JPEG, PNG, HEIC or HEIF photo. Export other formats as JPEG or continue without them.",
        "Choisissez une photo JPEG, PNG, HEIC ou HEIF. Exportez les autres formats en JPEG ou continuez sans ces photos.");
    }
    if (message) {
      fieldError("photos", message);
      photoStatus.textContent = t("New photos were not added.", "Les nouvelles photos n’ont pas été ajoutées.");
      return;
    }
    clearError("photos");
    photos.push(...added);
    showFiles();
  });

  function validation() {
    const errors = {};
    for (const name of ["location", "scope", "name"]) {
      if (!input(name).value.trim()) errors[name] = t("Complete this field.", "Remplissez ce champ.");
    }
    if (!input("email").value.trim() && !input("phone").value.trim()) {
      errors.email = errors.phone = t("Enter an email address or a phone number.", "Indiquez votre courriel ou votre téléphone.");
    } else if (!input("email").validity.valid) {
      errors.email = t("Enter a complete email address.", "Indiquez une adresse courriel complète.");
    }
    if (!input("height").validity.valid) errors.height = t("Enter a positive height in feet or metres.", "Indiquez une hauteur positive en pieds ou en mètres.");
    return errors;
  }
  function showErrors(errors) {
    const names = Object.keys(errors).filter(name => fieldError(name, errors[name]));
    if (!names.length) return;
    const first = input(names[0]);
    const details = first.closest("details");
    if (details) details.open = true;
    alertBox.textContent = t("Review the highlighted fields.", "Vérifiez les champs indiqués.");
    alertBox.hidden = false;
    first.focus();
  }
  function showReceipt(reference = "") {
    acceptedReference = reference;
    form.closest(".q-layout").hidden = true;
    document.getElementById("q-receipt").hidden = false;
    const referenceLine = document.getElementById("q-reference");
    referenceLine.hidden = !reference;
    const prefix = live ? t("Reference: ", "Référence : ") : t("Test reference: ", "Référence d’essai : ");
    referenceLine.textContent = reference ? prefix + reference : "";
    document.getElementById("q-receipt-heading").focus();
  }
  // Use the reviewed selection for both AJAX and a native Formspree verification handoff.
  form.addEventListener("formdata", event => {
    event.formData.delete("photos");
    for (const file of photos) event.formData.append("photos", file, file.name);
  });
  form.addEventListener("submit", async event => {
    event.preventDefault();
    if (busy || acceptedReference !== null) return;
    alertBox.hidden = true;
    const errors = validation();
    if (Object.keys(errors).length) { showErrors(errors); return; }
    const data = new FormData(form);
    if (!live) data.set("request_id", requestId);
    busy = true;
    submit.disabled = true;
    form.setAttribute("aria-busy", "true");
    progress.textContent = live ? t("Sending request…", "Envoi de la demande…") :
      t("Sending test request…", "Envoi de la demande d’essai…");
    try {
      const headers = {Accept: "application/json"};
      if (!live) headers["X-Quote-Locale"] = locale;
      const response = await fetch(form.action, {method: "POST", body: data, headers,
        credentials: live ? "omit" : "same-origin", redirect: "error",
        referrerPolicy: live ? "strict-origin-when-cross-origin" : "no-referrer"});
      if (live && response.status === 429) {
        focusAlert(t("Too many requests. Wait a moment and try again. Your details are still here.",
          "Trop de demandes. Patientez un moment et réessayez. Vos renseignements sont conservés."));
        return;
      }
      const photoRejection = t("The form service could not accept the photos. Remove them to send your request, or try fewer or smaller photos.",
        "Le service de formulaire a refusé les photos. Retirez-les pour envoyer votre demande ou réessayez avec moins de photos ou des fichiers plus petits.");
      if (live && photos.length && [413, 415].includes(response.status)) {
        showErrors({photos: photoRejection});
        return;
      }
      const result = response.status === 204 ? {} : await response.json();
      const issues = Array.isArray(result.errors) ? result.errors : [];
      const reference = typeof result.reference === "string" ? result.reference.trim() : "";
      const requiresVerification = live && (/captcha|challenge/i.test(result.next || "") ||
        [result.error, ...issues.map(issue => [issue.code, issue.field, issue.message].join(" "))].some(value => /captcha/i.test(value)));
      if (requiresVerification) {
        focusAlert(t("The form service needs additional verification. Your details are still here.",
          "Le service de formulaire demande une vérification supplémentaire. Vos renseignements sont conservés."));
        const verify = document.createElement("button");
        verify.type = "button";
        verify.textContent = t("Continue on Formspree", "Continuer sur Formspree");
        verify.addEventListener("click", () => {
          const errors = validation();
          if (Object.keys(errors).length) showErrors(errors);
          else form.submit();
        });
        alertBox.append(" ", verify);
        return;
      }
      const confirmed = live ? !result.error && !issues.length && result.ok !== false &&
        (result.ok === true || typeof result.next === "string" || response.status === 204) :
        result.status === "preview_received" && reference;
      if (response.ok && confirmed) {
        showReceipt(reference);
        form.reset();
        photos.length = 0;
      } else if (live) {
        const fieldErrors = Object.fromEntries(issues
          .filter(issue => fieldNames.includes(issue.field) && document.getElementById("q-error-" + issue.field))
          .map(issue => [issue.field, t(issue.message || "Check this field.", "Vérifiez ce renseignement.")]));
        if (issues.some(issue => issue.code === "NO_FILE_UPLOADS")) {
          fieldErrors.photos = t("Remove the photos and send your request. You can email the photos separately with your name and project city.",
            "Retirez les photos et envoyez votre demande. Vous pouvez ensuite les transmettre par courriel en indiquant votre nom et la ville du chantier.");
        } else if (issues.some(issue => issue.field === "photos" || ["TOO_MANY_FILES", "FILES_TOO_BIG"].includes(issue.code))) {
          fieldErrors.photos = photoRejection;
        }
        if (Object.keys(fieldErrors).length) showErrors(fieldErrors);
        else focusAlert(t("The form service could not confirm your request. Your details are still here. Try again or contact us by email.",
          "Le service de formulaire n’a pas pu confirmer votre demande. Vos renseignements sont conservés. Réessayez ou écrivez-nous par courriel."));
      } else if (result.fields && Object.keys(result.fields).length) {
        showErrors(result.fields);
      } else {
        focusAlert(result.message || t("The request could not be confirmed. Your fields are still here. Try again.",
          "L’envoi n’a pu être confirmé. Vos renseignements sont conservés dans le formulaire. Réessayez."));
      }
    } catch {
      focusAlert(live ? t("Delivery could not be confirmed. Your details are still here. Try again or contact us by email.",
        "L’envoi n’a pu être confirmé. Vos renseignements sont conservés. Réessayez ou écrivez-nous par courriel.") :
        t("Delivery could not be confirmed. Your fields and selected photos are still here. Try again.",
          "L’envoi n’a pu être confirmé. Vos renseignements et vos photos sont encore dans le formulaire. Réessayez."));
    } finally {
      progress.textContent = "";
      busy = false;
      submit.disabled = false;
      form.removeAttribute("aria-busy");
    }
  });
  const nativeContact = document.getElementById("q-native-contact");
  if (nativeContact) {
    nativeContact.disabled = true;
    nativeContact.hidden = true;
    document.getElementById("q-contact-fields").hidden = false;
  }
  form.noValidate = true;
  submit.disabled = false;
})();
