"""Accessible English and Canadian French quote form for the static-site builder."""
from html import escape
import json

from assets import asset_url
from city_content import quote_city_locations
from offerings import OFFERINGS
from site_data import FORMSPREE_ENDPOINT, PHONE_DISPLAY, PHONE_E164, QUOTE_EMAIL, RELEASE_PAGES, ROUTES


START_WINDOWS = {
    "": ("Still deciding", "À déterminer"),
    "this-month": ("This month", "Ce mois-ci"),
    "next-month": ("Next month", "Le mois prochain"),
    "later": ("After next month", "Après le mois prochain"),
    "flexible": ("My timing is flexible", "Mes dates sont flexibles"),
}


def render_quote(lang, release_candidate=False):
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

    def select_field(name, label, choices, hint_id=None):
        options = ''.join(f'<option value="{value}">{escape(caption)}</option>'
                          for value, caption in choices)
        description = f"{hint_id} q-error-{name}" if hint_id else f"q-error-{name}"
        return (f'<div class="q-field"><label for="q-{name}">{label}</label>'
                f'<select id="q-{name}" name="{name}" aria-describedby="{description}">'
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
    start_window = select_field("start_window", t("Approximate start", "Période de début souhaitée"),
                                [(value, t(*labels)) for value, labels in START_WINDOWS.items()], "q-timing-help")
    mail = input_field("email", t("Email", "Courriel"), 'type="email" autocomplete="email" maxlength="254"', False)
    phone = input_field("phone", t("Phone", "Téléphone"), 'type="tel" autocomplete="tel" maxlength="40"', False)
    city_locations = quote_city_locations(locale)

    if release_candidate:
        form_attributes = f'action="{FORMSPREE_ENDPOINT}" data-transport="formspree"'
        title = RELEASE_PAGES["quote"][0][french]
        email_link = f'<a href="mailto:{QUOTE_EMAIL}">{QUOTE_EMAIL}</a>'
        contact_hidden = ' hidden'
        native_contact = f'''<fieldset id="q-native-contact">
          {input_field("reply_contact", t("Email address or phone number", "Courriel ou numéro de téléphone"), 'maxlength="254" required', False)}
          </fieldset>'''
        # Formspree uses this language for its native confirmation and verification screens.
        provider_language = f'<input type="hidden" name="_language" value="{locale}">'
        honeypot = "_gotcha"
        privacy = t("Formspree receives your contact details, project description and any photos you attach so Scaffold Services can review your request.", "Formspree reçoit vos coordonnées, la description du chantier et les photos que vous joignez pour que Scaffold Services puisse étudier votre demande.")
        noscript = t("Enter the project city and choose a service or package if you already have one in mind. After you send the form, Formspree will show its confirmation or verification page.", "Indiquez la ville du chantier et choisissez un service ou un forfait si vous en avez un en tête. Après l’envoi, Formspree affichera sa page de confirmation ou de vérification.")
        disabled = ''
        submit_label = t("Send quote request", "Envoyer la demande de soumission")
        aside_title = t("Prefer to email?", "Vous préférez le courriel?")
        aside_note = t("Send your name, project city and a short description of the work to", "Envoyez votre nom, la ville du chantier et une courte description des travaux à") + f" {email_link}."
        receipt_title = t("Quote request received", "Demande de soumission reçue")
        receipt_note = t("We’ll review your site details and contact you about access, availability and the written quote. Delivery and installation dates are agreed separately.", "Nous examinerons les renseignements sur le chantier et communiquerons avec vous au sujet des accès, des disponibilités et de la soumission écrite. Les dates de livraison et de montage seront convenues séparément.")
        another = t("Start another quote request", "Faire une autre demande de soumission")
    else:
        form_attributes = 'action="/api/quote" data-transport="preview" novalidate'
        title = t("Request a scaffold quote", "Demander une soumission")
        contact_hidden = native_contact = provider_language = ''
        honeypot = "website"
        privacy = t("We use your contact details, project description and photos to review the request.", "Vos coordonnées, la description et les photos servent à étudier votre demande.")
        noscript = t("Enable JavaScript to send a test request from this preview.", "Activez JavaScript pour envoyer une demande d’essai dans cet aperçu.")
        disabled = ' disabled'
        submit_label = t("Send test request", "Envoyer la demande d’essai")
        aside_title = t("Before you send", "Avant l’envoi")
        aside_note = t("This preview accepts test enquiries only. Use sample contact details and photos. The request goes to a private local test receiver.", "Cet aperçu accepte seulement des demandes d’essai. Utilisez des coordonnées et des photos fictives. La demande est enregistrée dans un espace d’essai local et privé.")
        receipt_title = t("Test enquiry received", "Demande d’essai reçue")
        receipt_note = t("Your sample request reached the private preview receiver. This test does not reserve equipment or dates.", "Votre demande a été enregistrée dans l’espace d’essai privé. Cet essai ne réserve ni équipement ni date.")
        another = t("Start another test request", "Faire une autre demande d’essai")

    return f"""
<link rel="stylesheet" href="{asset_url('quote.css')}">
<section class="quote-page" aria-labelledby="quote-heading">
  <header class="quote-intro">
    <h1 id="quote-heading">{title}</h1>
    <p>{t("Tell us where you need access, what your trade will do and what needs to stay open.", "Indiquez où vous avez besoin d’accès, quels travaux sont prévus et quels espaces doivent rester ouverts.")}</p>
  </header>
  <div class="q-layout">
    <form id="quote-form" method="post" enctype="multipart/form-data" {form_attributes} data-locale="{locale}" data-city-locations="{escape(json.dumps(city_locations))}">
      <input type="hidden" name="locale" value="{locale}">{provider_language}
      <p class="q-required-guide">{t("To request a quote, enter your name, an email or phone number, the city or postal code, and a short description. All other details are optional.", "Pour demander une soumission, indiquez votre nom, un courriel ou un numéro de téléphone, la ville ou le code postal et une courte description. Les autres renseignements sont facultatifs.")}
        {t("To discuss your project,", "Pour discuter de votre projet,")} <a class="business-phone" href="tel:{PHONE_E164}">{t("call", "appelez le")} {PHONE_DISPLAY}</a>.</p>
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
          <p id="q-photo-help">{t("Show the work area, the unloading route or an entrance that must stay open. Attach up to 3 photos, 5 MiB each, in JPEG, PNG, HEIC or HEIF format.", "Montrez la zone de travail, le trajet depuis le point de déchargement ou une entrée qui doit rester ouverte. Joignez jusqu’à 3 photos de 5 Mio chacune, au format JPEG, PNG, HEIC ou HEIF.")}</p>
          <input type="file" name="photos" id="q-photos" multiple accept="image/jpeg,image/png,image/heic,image/heif,.heic,.heif" aria-describedby="q-photo-help q-error-photos">
          {field_error("photos")}<ul id="q-files" aria-label="{t('Selected photos', 'Photos sélectionnées')}"></ul>
          <p id="q-photo-status" class="q-note" role="status"></p>
          <a href="{ROUTES['checklist'][french]}" target="_blank" rel="noopener">{t("Printable site visit checklist (opens in a new tab)", "Liste de visite de chantier à imprimer (s’ouvre dans un nouvel onglet)")}</a>
        </div>
        <details class="q-details"><summary>{t("Add timing and dimensions", "Préciser le calendrier et les dimensions")} <small>({optional})</small></summary>
          <div class="q-optional">
            <p id="q-timing-help">{t("Choose a start window or enter a target date. If you give both, we’ll use the date to plan your quote.", "Choisissez une période ou indiquez une date de début. Si vous précisez les deux, nous utiliserons la date pour préparer votre soumission.")}</p>
            <div class="q-pair">{start_window}
              {input_field("target_date", t("Target start date", "Date de début souhaitée"), 'type="date"')}</div>
            {input_field("duration", t("Rental duration", "Durée de location"), 'maxlength="100"')}
            <div class="q-height">{input_field("height", t("Approximate work height", "Hauteur de travail approximative"), 'type="number" min="0.01" max="10000" step="any" inputmode="decimal"')}
              {unit}</div>
          </div>
        </details>
        <p class="q-field"><a href="{ROUTES['worksheet'][french]}" target="_blank" rel="noopener">{t("Printable quote comparison worksheet (opens in a new tab)", "Grille de comparaison des soumissions à imprimer (s’ouvre dans un nouvel onglet)")}</a></p>
      </fieldset>
      <fieldset>
        <legend>{t("Contact details", "Vos coordonnées")}</legend>
        {input_field("name", t("Name", "Nom"), 'autocomplete="name" maxlength="120" required', False)}
        {native_contact}
        <div class="q-fieldgroup" id="q-contact-fields"{contact_hidden}><p id="q-contact-help">{t("Provide an email address or a phone number.", "Indiquez votre courriel ou votre numéro de téléphone.")}</p>
          <div class="q-pair">{mail}{phone}</div></div>
        <div class="q-pair">{input_field("company", t("Company", "Entreprise"), 'autocomplete="organization" maxlength="160"')}{language}</div>
      </fieldset>
      <div hidden inert><label for="q-website">{t("Website", "Site Web")}</label><input id="q-website" tabindex="-1" autocomplete="off" name="{honeypot}"></div>
      <p class="q-privacy">{privacy} <a href="{t('/privacy/', '/fr/confidentialite/')}">{t("Privacy details", "Confidentialité")}</a>.</p>
      <noscript><p>{noscript}</p></noscript>
      <button id="q-submit" class="q-submit" type="submit"{disabled}>{submit_label}</button>
      <p id="q-progress" role="status"></p>
    </form>
    <aside class="q-aside"><h2>{aside_title}</h2>
      <p>{aside_note}</p>
      <h3>{t("For a written quote", "Pour une soumission écrite")}</h3>
      <p>{t("Site access, crew availability and rental duration determine the scope. Delivery and installation dates are agreed separately.", "L’accès au chantier, la disponibilité de l’équipe et la durée de location déterminent la portée de la soumission. Les dates de livraison et de montage sont convenues séparément.")}</p>
    </aside>
  </div>
  <section id="q-receipt" class="q-receipt" aria-labelledby="q-receipt-heading" hidden>
    <h2 id="q-receipt-heading" tabindex="-1">{receipt_title}</h2>
    <p>{receipt_note}</p>
    <p id="q-reference"></p><a href="{t('/quote/', '/fr/soumission/')}">{another}</a>
  </section>
</section>
<script src="{asset_url('quote.js')}" defer></script>
"""
