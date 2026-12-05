"""Accessible English and Canadian French quote form for the static-site builder."""
from html import escape
import json

from city_content import CITY_PAGES, city_name
from offerings import OFFERINGS


def render_quote(lang):
    french = lang.lower().startswith("fr")
    locale = "fr" if french else "en"

    def t(en, fr):
        return fr if french else en

    def input_field(name, label, attributes='', optional=True):
        optional_text = t("optional", "facultatif")
        note = f' <small>({optional_text})</small>' if optional else ''
        return (f'<div class="q-field"><label for="q-{name}">{label}{note}</label>'
                f'<input id="q-{name}" name="{name}" {attributes} '
                f'aria-describedby="q-error-{name}">{field_error(name)}</div>')

    def field_error(name):
        return f'<span id="q-error-{name}" class="q-error" hidden></span>'

    def select_field(name, label, choices):
        options = ''.join(f'<option value="{value}">{escape(caption)}</option>'
                          for value, caption in choices)
        return (f'<div class="q-field"><label for="q-{name}">{label}</label>'
                f'<select id="q-{name}" name="{name}" aria-describedby="q-error-{name}">'
                f'{options}</select>{field_error(name)}</div>')

    optional = t("optional", "facultatif")
    unsure = t("Unsure", "À déterminer")
    service = select_field("service", t("Scaffold service", "Service d’échafaudage"),
                           [("", unsure), ("exterior", t("Storefront or low-rise façade", "Devanture ou façade de faible hauteur")),
                            ("interior", t("Interior access", "Accès intérieur"))])
    package_options = ''.join(
        f'<option value="{slug}" data-service="{item["service"]}">{escape(item["name"][french])}</option>'
        for slug, item in OFFERINGS.items()
    )
    language = select_field("preferred_language", t("Preferred contact language", "Langue de communication souhaitée"),
                            [("", t("No preference", "Aucune préférence")), ("en", t("English", "Anglais")), ("fr", t("French", "Français"))])
    unit = select_field("height_unit", t("Unit", "Unité"), [("ft", t("Feet", "Pieds")), ("m", t("Metres", "Mètres"))])
    mail = input_field("email", t("Email", "Courriel"), 'type="email" autocomplete="email" maxlength="254"', False)
    phone = input_field("phone", t("Phone", "Téléphone"), 'type="tel" autocomplete="tel" maxlength="40"', False)
    city_locations = {slug: city_name(guide, locale) + ", ON" for slug, guide in CITY_PAGES.items()}
    for guide in CITY_PAGES.values():
        for name in guide.get("municipalities", ()):
            city_locations[name.lower()] = name + ", ON"
    return f"""
<link rel="stylesheet" href="/assets/quote.css">
<section class="quote-page" aria-labelledby="quote-heading">
  <header class="quote-intro">
    <h1 id="quote-heading">{t("Request a scaffold quote", "Demander une soumission")}</h1>
    <p>{t("Tell us where you need access, what your trade will do and what needs to stay open.", "Indiquez où vous avez besoin d’accès, quels travaux sont prévus et quels espaces doivent rester ouverts.")}</p>
  </header>
  <div class="q-layout">
    <form id="quote-form" method="post" action="/api/quote" enctype="multipart/form-data" data-locale="{locale}" data-city-locations="{escape(json.dumps(city_locations))}" novalidate>
      <input type="hidden" name="locale" value="{locale}">
      <p class="q-required-guide">{t("To request a quote, enter your name, an email or phone number, the city or postal code, and a short description. All other details are optional.", "Pour demander une soumission, indiquez votre nom, un courriel ou un numéro de téléphone, la ville ou le code postal et une courte description. Les autres renseignements sont facultatifs.")}</p>
      <div id="q-alert" class="q-alert" role="alert" tabindex="-1" hidden></div>
      <fieldset>
        <legend>{t("Your project", "Votre projet")}</legend>
        {input_field("location", t("City or postal code", "Ville ou code postal"), 'autocomplete="off" maxlength="140" required', False)}
        {service}
        <div class="q-field"><label for="q-package">{t("Access package or equipment", "Forfait d’accès ou matériel")} <small>({optional})</small></label>
          <select id="q-package" name="package" aria-describedby="q-error-package">
            <option value="">{t("Help me choose", "À déterminer")}</option>{package_options}
          </select>{field_error("package")}</div>
        <div class="q-field"><label for="q-scope">{t("What work needs scaffold access?", "Quels travaux nécessitent un échafaudage?")}</label>
          <textarea id="q-scope" name="scope" rows="4" required maxlength="4000" aria-describedby="q-error-scope"></textarea>{field_error("scope")}</div>
        <div class="q-field"><label for="q-access">{t("What needs to stay open while the work is underway?", "Quels espaces doivent rester ouverts pendant les travaux?")} <small>({optional})</small></label>
          <textarea id="q-access" name="access" rows="2" maxlength="1500" aria-describedby="q-error-access"></textarea>{field_error("access")}</div>
        <div class="q-photos q-field"><label for="q-photos">{t("Project photos", "Photos du projet")} <small>({optional})</small></label>
          <p id="q-photo-help">{t("A wide view, the route from unloading to the work area and any entrance that must stay open are useful. Add up to 3 JPEG, PNG or HEIC photos, 5 MiB each.", "Une vue d’ensemble, le trajet du point de déchargement à la zone de travail et toute entrée à garder ouverte nous aideront. Joignez jusqu’à 3 photos JPEG, PNG ou HEIC de 5 Mio chacune.")}</p>
          <input type="file" name="photos" id="q-photos" multiple accept="image/jpeg,image/png,image/heic,image/heif,.heic,.heif" aria-describedby="q-photo-help q-error-photos">
          {field_error("photos")}<ul id="q-files" aria-label="{t('Selected photos', 'Photos sélectionnées')}"></ul>
          <p id="q-photo-status" class="q-note" role="status"></p>
        </div>
        <details class="q-details"><summary>{t("Add timing and dimensions", "Préciser le calendrier et les dimensions")} <small>({optional})</small></summary>
          <div class="q-optional">
            <p>{t("Share the details you know. You can request a quote before confirming dates or height.", "Indiquez ce que vous savez déjà. Vous pouvez demander une soumission même si la date ou la hauteur reste à préciser.")}</p>
            <div class="q-pair">{input_field("target_date", t("Target start date", "Date de début souhaitée"), 'type="date"')}
              {input_field("duration", t("Rental duration", "Durée de location"), 'maxlength="100"')}</div>
            <div class="q-height">{input_field("height", t("Approximate work height", "Hauteur de travail approximative"), 'type="number" min="0.01" max="10000" step="any" inputmode="decimal"')}
              {unit}</div>
          </div>
        </details>
      </fieldset>
      <fieldset>
        <legend>{t("Contact details", "Vos coordonnées")}</legend>
        {input_field("name", t("Name", "Nom"), 'autocomplete="name" maxlength="120" required', False)}
        <div class="q-fieldgroup"><p id="q-contact-help">{t("Provide an email address or a phone number.", "Indiquez votre courriel ou votre numéro de téléphone.")}</p>
          <div class="q-pair">{mail}{phone}</div></div>
        <div class="q-pair">{input_field("company", t("Company", "Entreprise"), 'autocomplete="organization" maxlength="160"')}{language}</div>
      </fieldset>
      <div hidden inert><label for="q-website">Website</label><input id="q-website" tabindex="-1" autocomplete="off" name="website"></div>
      <p class="q-privacy">{t("We use your contact details, project description and photos to review the request.", "Vos coordonnées, la description et les photos servent à étudier votre demande.")} <a href="{t('/privacy/', '/fr/confidentialite/')}">{t("Privacy details", "Confidentialité")}</a>.</p>
      <noscript><p>{t("Enable JavaScript to send a test request from this preview.", "Activez JavaScript pour envoyer une demande d’essai dans cet aperçu.")}</p></noscript>
      <button id="q-submit" class="q-submit" type="submit" disabled>{t("Send test request", "Envoyer la demande d’essai")}</button>
      <p id="q-progress" role="status"></p>
    </form>
    <aside class="q-aside"><h2>{t("Before you send", "Avant l’envoi")}</h2>
      <p>{t("This preview accepts test enquiries only. Use sample contact details and photos. The request goes to a private local test receiver.", "Cet aperçu accepte seulement des demandes d’essai. Utilisez des coordonnées et des photos fictives. La demande est enregistrée dans un espace d’essai local et privé.")}</p>
      <h3>{t("For a written quote", "Pour une soumission écrite")}</h3>
      <p>{t("Site access, crew availability and rental duration determine the scope. Delivery and installation dates are agreed separately.", "L’accès au chantier, la disponibilité de l’équipe et la durée de location déterminent la portée de la soumission. Les dates de livraison et de montage sont convenues séparément.")}</p>
    </aside>
  </div>
  <section id="q-receipt" class="q-receipt" aria-labelledby="q-receipt-heading" hidden>
    <h2 id="q-receipt-heading" tabindex="-1">{t("Test enquiry received", "Demande d’essai reçue")}</h2>
    <p>{t("Your sample request reached the private preview receiver. This test does not reserve equipment or dates.", "Votre demande a été enregistrée dans l’espace d’essai privé. Cet essai ne réserve ni équipement ni date.")}</p>
    <p id="q-reference"></p><a href="{t('/quote/', '/fr/soumission/')}">{t("Start another test request", "Faire une autre demande d’essai")}</a>
  </section>
</section>
<script src="/assets/quote.js" defer></script>
"""
