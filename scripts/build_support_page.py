#!/usr/bin/env python3
"""Build docs/support-wxstation.html in all 13 app locales."""

from pathlib import Path

EMAIL = "castellanosoftware@outlook.com"
PRIVACY = "https://ignaciocastellanoestrella-tech.github.io/Privacy-Policy/privacy-policy-weather-station.html"
API_GUIDE = "https://ignaciocastellanoestrella-tech.github.io/manual-api-key/"
WU = "https://www.wunderground.com/"
APPLE_REPORT = "https://reportaproblem.apple.com/"

LOCALES = [
    ("es-ES", "Español"),
    ("en-US", "English"),
    ("cs-CZ", "Čeština"),
    ("da-DK", "Dansk"),
    ("de-DE", "Deutsch"),
    ("fr-FR", "Français"),
    ("it-IT", "Italiano"),
    ("nb-NO", "Norsk"),
    ("nl-NL", "Nederlands"),
    ("pl-PL", "Polski"),
    ("pt-PT", "Português"),
    ("sv-SE", "Svenska"),
    ("tr-TR", "Türkçe"),
]

CONTENT = {
    "es-ES": {
        "title": "Soporte (es-ES)",
        "need_help": "¿Necesitas ayuda? Escríbenos por correo. Solemos responder en unos días laborables.",
        "card": (
            "WXStation Connect es una app para iPhone e iPad que te permite consultar tus estaciones meteorológicas "
            "de Weather Underground (PWS): tiempo actual, histórico, gráficas, previsión, calidad del aire, fase lunar, "
            "widgets y más. También existe una versión para Android. Desarrollada por <strong>Castellano Software</strong>; "
            "esta app <strong>no está afiliada, respaldada ni patrocinada</strong> por Weather Underground ni The Weather Company."
        ),
        "contact": "Contacto",
        "contact_body": (
            "Indica modelo del dispositivo, versión del sistema (iOS / Android), versión de la app y una descripción "
            "breve del problema. Las capturas de pantalla ayudan."
        ),
        "faq": "Preguntas frecuentes",
        "api_q": "¿Cómo configuro la API key de Weather Underground?",
        "api_a": "La app necesita una API key PWS de tu cuenta de Weather Underground. Guía paso a paso:",
        "api_link": "guía manual-api-key",
        "nodata_q": "La app no muestra datos / aparece «--»",
        "nodata": [
            "Comprueba que la API key sea válida y esté vinculada a tu estación en Weather Underground.",
            "Verifica que el ID de estación sea correcto en Ajustes.",
            "Confirma que la estación esté en línea y subiendo datos en wunderground.com.",
            "Revisa la conexión a internet.",
        ],
        "widgets_q": "Los widgets no se actualizan",
        "widgets": [
            "<strong>iOS:</strong> los widgets se actualizan según el sistema; usa el botón de refresco del widget o abre la app para forzar una actualización.",
            "<strong>Android:</strong> desactiva restricciones de batería para WXStation Connect; algunos fabricantes limitan el trabajo en segundo plano.",
            "Quita y vuelve a añadir el widget tras cambiar estación o API key.",
        ],
        "pro_q": "WXStation Pro (compra única)",
        "pro_intro": (
            "WXStation Pro es una <strong>compra única</strong> (sin suscripción). Añadir varias estaciones meteorológicas "
            "es <strong>gratis para todos</strong> — no necesitas Pro para guardar ni cambiar de estación."
        ),
        "pro_unlocks": "Pro desbloquea:",
        "pro_features": [
            "<strong>Temas exclusivos</strong> de la app (esquemas de color Pro claro y oscuro)",
            "<strong>Histórico ampliado</strong> (análisis histórico completo)",
            "<strong>Gráficas diarias interactivas</strong> (pestaña Gráficas)",
            "<strong>Previsión meteorológica a 5 días</strong> (pestaña Previsión)",
        ],
        "pro_billing": [
            "En iPhone e iPad, las compras las procesa la App Store de Apple.",
            "Para restaurar en un dispositivo nuevo, abre la app y pulsa <em>Restaurar compras</em> (mismo Apple ID que la compra original).",
            'Reembolsos y facturación los gestiona Apple — consulta <a href="{apple}" target="_blank" rel="noopener">Informar de un problema</a> en tu cuenta de Apple.',
        ],
        "privacy_q": "Privacidad y datos",
        "privacy_a": "WXStation Connect no recopila datos personales. Tu API key permanece en el dispositivo. Consulta nuestra",
        "privacy_link": "Política de Privacidad",
        "links_q": "Enlaces útiles",
        "link_privacy": "Política de Privacidad",
        "link_api": "Guía de configuración de API key",
        "link_wu": "Weather Underground",
    },
    "en-US": {
        "title": "Support (en-US)",
        "need_help": "Need help? Contact us by email. We usually reply within a few business days.",
        "card": (
            "WXStation Connect is an iPhone and iPad app that lets you monitor your Weather Underground (PWS) stations — "
            "current conditions, history, graphs, forecast, air quality, moon phase, home-screen widgets, and more. "
            "A version for Android is also available. Developed by <strong>Castellano Software</strong>; this app is "
            "<strong>not affiliated with, endorsed by, or sponsored by</strong> Weather Underground or The Weather Company."
        ),
        "contact": "Contact",
        "contact_body": (
            "Please include your device model, OS version (iOS / Android), app version, and a short description of the issue. "
            "Screenshots help."
        ),
        "faq": "Frequently asked questions",
        "api_q": "How do I set up my Weather Underground API key?",
        "api_a": "The app needs a PWS API key from your Weather Underground account. Step-by-step guide:",
        "api_link": "manual-api-key guide",
        "nodata_q": 'The app shows no data / "--"',
        "nodata": [
            "Check that your API key is valid and linked to your station in Weather Underground.",
            "Make sure the station ID is correct in Settings.",
            "Verify the station is online and uploading data on wunderground.com.",
            "Check your internet connection.",
        ],
        "widgets_q": "Widgets are not updating",
        "widgets": [
            "<strong>iOS:</strong> widgets refresh on a schedule controlled by the system; use the refresh button on the widget or open the app to force an update.",
            "<strong>Android:</strong> disable battery restrictions for WXStation Connect; some manufacturers limit background work.",
            "Remove and re-add the widget after changing station or API key.",
        ],
        "pro_q": "WXStation Pro (one-time purchase)",
        "pro_intro": (
            "WXStation Pro is a <strong>one-time purchase</strong> (no subscription). Adding multiple weather stations is "
            "<strong>free for everyone</strong> — you do not need Pro to save or switch between stations."
        ),
        "pro_unlocks": "Pro unlocks:",
        "pro_features": [
            "<strong>Exclusive app themes</strong> (light and dark Pro colour schemes)",
            "<strong>Extended history</strong> (full historical analysis)",
            "<strong>Interactive daily charts</strong> (Graphs tab)",
            "<strong>5-day weather forecast</strong> (Forecast tab)",
        ],
        "pro_billing": [
            "On iPhone and iPad, purchases are processed by the Apple App Store.",
            "To restore on a new device, open the app and tap <em>Restore purchases</em> (same Apple ID as the original purchase).",
            'Refunds and billing issues are handled by Apple — see <a href="{apple}" target="_blank" rel="noopener">Report a Problem</a> in your Apple account.',
        ],
        "privacy_q": "Privacy & data",
        "privacy_a": "WXStation Connect does not collect personal data. Your API key stays on your device. See our",
        "privacy_link": "Privacy Policy",
        "links_q": "Useful links",
        "link_privacy": "Privacy Policy",
        "link_api": "API key setup guide",
        "link_wu": "Weather Underground",
    },
    "cs-CZ": {
        "title": "Podpora (cs-CZ)",
        "need_help": "Potřebujete pomoc? Napište nám e-mailem. Obvykle odpovídáme během několika pracovních dnů.",
        "card": (
            "WXStation Connect je aplikace pro iPhone a iPad, která umožňuje sledovat vaše meteorologické stanice "
            "Weather Underground (PWS) — aktuální podmínky, historii, grafy, předpověď, kvalitu ovzduší, fázi Měsíce, "
            "widgety a další. K dispozici je také verze pro Android. Vyvíjí <strong>Castellano Software</strong>; "
            "tato aplikace <strong>není spojena s, schválena ani sponzorována</strong> společností Weather Underground "
            "ani The Weather Company."
        ),
        "contact": "Kontakt",
        "contact_body": "Uveďte model zařízení, verzi systému (iOS / Android), verzi aplikace a stručný popis problému. Snímky obrazovky pomohou.",
        "faq": "Časté dotazy",
        "api_q": "Jak nastavím API klíč Weather Underground?",
        "api_a": "Aplikace potřebuje PWS API klíč z vašeho účtu Weather Underground. Podrobný návod:",
        "api_link": "návod manual-api-key",
        "nodata_q": "Aplikace nezobrazuje data / «--»",
        "nodata": [
            "Zkontrolujte, zda je API klíč platný a propojený se stanicí ve Weather Underground.",
            "Ověřte správnost ID stanice v Nastavení.",
            "Ujistěte se, že stanice je online a nahrává data na wunderground.com.",
            "Zkontrolujte připojení k internetu.",
        ],
        "widgets_q": "Widgety se neaktualizují",
        "widgets": [
            "<strong>iOS:</strong> widgety se obnovují podle plánu systému; použijte tlačítko obnovení na widgetu nebo otevřete aplikaci.",
            "<strong>Android:</strong> vypněte omezení baterie pro WXStation Connect; někteří výrobci omezují práci na pozadí.",
            "Po změně stanice nebo API klíče widget odeberte a znovu přidejte.",
        ],
        "pro_q": "WXStation Pro (jednorázový nákup)",
        "pro_intro": "WXStation Pro je <strong>jednorázový nákup</strong> (bez předplatného). Přidání více stanic je <strong>zdarma pro všechny</strong> — Pro nepotřebujete pro ukládání ani přepínání stanic.",
        "pro_unlocks": "Pro odemkne:",
        "pro_features": [
            "<strong>Exkluzivní motivy</strong> aplikace (světlé a tmavé Pro schéma)",
            "<strong>Rozšířená historie</strong> (úplná historická analýza)",
            "<strong>Interaktivní denní grafy</strong> (záložka Grafy)",
            "<strong>5denní předpověď počasí</strong> (záložka Předpověď)",
        ],
        "pro_billing": [
            "Na iPhonu a iPadu nákupy zpracovává Apple App Store.",
            "Pro obnovení na novém zařízení otevřete aplikaci a klepněte na <em>Obnovit nákupy</em> (stejné Apple ID).",
            'Vrácení peněz a fakturaci řeší Apple — viz <a href="{apple}" target="_blank" rel="noopener">Nahlásit problém</a>.',
        ],
        "privacy_q": "Soukromí a data",
        "privacy_a": "WXStation Connect nesbírá osobní údaje. Váš API klíč zůstává v zařízení. Viz naše",
        "privacy_link": "Zásady ochrany osobních údajů",
        "links_q": "Užitečné odkazy",
        "link_privacy": "Zásady ochrany osobních údajů",
        "link_api": "Návod k nastavení API klíče",
        "link_wu": "Weather Underground",
    },
    "da-DK": {
        "title": "Support (da-DK)",
        "need_help": "Brug for hjælp? Kontakt os på e-mail. Vi svarer som regel inden for få hverdage.",
        "card": (
            "WXStation Connect er en iPhone- og iPad-app, der lader dig overvåge dine Weather Underground (PWS)-stationer — "
            "aktuelle forhold, historik, grafer, prognose, luftkvalitet, månefase, widgets og mere. En Android-version findes også. "
            "Udviklet af <strong>Castellano Software</strong>; denne app er <strong>ikke tilknyttet, godkendt eller sponsoreret af</strong> "
            "Weather Underground eller The Weather Company."
        ),
        "contact": "Kontakt",
        "contact_body": "Angiv enhedsmodel, OS-version (iOS / Android), app-version og en kort beskrivelse af problemet. Skærmbilleder hjælper.",
        "faq": "Ofte stillede spørgsmål",
        "api_q": "Hvordan konfigurerer jeg min Weather Underground API-nøgle?",
        "api_a": "Appen kræver en PWS API-nøgle fra din Weather Underground-konto. Trin-for-trin guide:",
        "api_link": "manual-api-key guide",
        "nodata_q": "Appen viser ingen data / «--»",
        "nodata": [
            "Kontrollér at API-nøglen er gyldig og knyttet til din station i Weather Underground.",
            "Sørg for at stations-ID er korrekt under Indstillinger.",
            "Bekræft at stationen er online og uploader data på wunderground.com.",
            "Tjek din internetforbindelse.",
        ],
        "widgets_q": "Widgets opdateres ikke",
        "widgets": [
            "<strong>iOS:</strong> widgets opdateres efter systemets plan; brug opdateringsknappen på widgetten eller åbn appen.",
            "<strong>Android:</strong> deaktiver batteribegrænsninger for WXStation Connect; nogle producenter begrænser baggrundsarbejde.",
            "Fjern og tilføj widgetten igen efter ændring af station eller API-nøgle.",
        ],
        "pro_q": "WXStation Pro (engangskøb)",
        "pro_intro": "WXStation Pro er et <strong>engangskøb</strong> (intet abonnement). At tilføje flere stationer er <strong>gratis for alle</strong> — du behøver ikke Pro for at gemme eller skifte station.",
        "pro_unlocks": "Pro låser op for:",
        "pro_features": [
            "<strong>Eksklusive app-temaer</strong> (lyse og mørke Pro-farveskemaer)",
            "<strong>Udvidet historik</strong> (fuld historisk analyse)",
            "<strong>Interaktive daglige grafer</strong> (fanen Grafer)",
            "<strong>5-dages vejrudsigt</strong> (fanen Prognose)",
        ],
        "pro_billing": [
            "På iPhone og iPad behandles køb af Apple App Store.",
            "For at gendanne på en ny enhed, åbn appen og tryk <em>Gendan køb</em> (samme Apple ID).",
            'Refusioner håndteres af Apple — se <a href="{apple}" target="_blank" rel="noopener">Rapportér et problem</a>.',
        ],
        "privacy_q": "Privatliv og data",
        "privacy_a": "WXStation Connect indsamler ikke persondata. Din API-nøgle forbliver på enheden. Se vores",
        "privacy_link": "Privatlivspolitik",
        "links_q": "Nyttige links",
        "link_privacy": "Privatlivspolitik",
        "link_api": "Guide til API-nøgle",
        "link_wu": "Weather Underground",
    },
    "de-DE": {
        "title": "Support (de-DE)",
        "need_help": "Brauchen Sie Hilfe? Schreiben Sie uns per E-Mail. Wir antworten in der Regel innerhalb weniger Werktage.",
        "card": (
            "WXStation Connect ist eine iPhone- und iPad-App zur Überwachung Ihrer Weather-Underground-Stationen (PWS) — "
            "aktuelle Werte, Verlauf, Diagramme, Vorhersage, Luftqualität, Mondphase, Widgets und mehr. "
            "Eine Android-Version ist ebenfalls verfügbar. Entwickelt von <strong>Castellano Software</strong>; "
            "diese App ist <strong>nicht mit Weather Underground oder The Weather Company verbunden, von ihnen empfohlen oder gesponsert</strong>."
        ),
        "contact": "Kontakt",
        "contact_body": "Bitte Gerätemodell, OS-Version (iOS / Android), App-Version und eine kurze Problembeschreibung angeben. Screenshots helfen.",
        "faq": "Häufig gestellte Fragen",
        "api_q": "Wie richte ich meinen Weather-Underground-API-Schlüssel ein?",
        "api_a": "Die App benötigt einen PWS-API-Schlüssel von Ihrem Weather-Underground-Konto. Schritt-für-Schritt-Anleitung:",
        "api_link": "manual-api-key Anleitung",
        "nodata_q": "Die App zeigt keine Daten / «--»",
        "nodata": [
            "Prüfen Sie, ob der API-Schlüssel gültig und mit Ihrer Station bei Weather Underground verknüpft ist.",
            "Stellen Sie sicher, dass die Stations-ID in den Einstellungen korrekt ist.",
            "Überprüfen Sie, ob die Station online ist und Daten auf wunderground.com hochlädt.",
            "Prüfen Sie Ihre Internetverbindung.",
        ],
        "widgets_q": "Widgets werden nicht aktualisiert",
        "widgets": [
            "<strong>iOS:</strong> Widgets aktualisieren sich nach Systemplan; nutzen Sie die Aktualisierungstaste am Widget oder öffnen Sie die App.",
            "<strong>Android:</strong> Deaktivieren Sie Akku-Beschränkungen für WXStation Connect; manche Hersteller limitieren Hintergrundarbeit.",
            "Entfernen und fügen Sie das Widget nach Stations- oder API-Änderung erneut hinzu.",
        ],
        "pro_q": "WXStation Pro (Einmalkauf)",
        "pro_intro": "WXStation Pro ist ein <strong>Einmalkauf</strong> (kein Abo). Mehrere Stationen hinzuzufügen ist <strong>für alle kostenlos</strong> — Pro ist nicht nötig zum Speichern oder Wechseln von Stationen.",
        "pro_unlocks": "Pro schaltet frei:",
        "pro_features": [
            "<strong>Exklusive App-Designs</strong> (helle und dunkle Pro-Farbschemata)",
            "<strong>Erweiterter Verlauf</strong> (vollständige historische Analyse)",
            "<strong>Interaktive Tagesdiagramme</strong> (Registerkarte Diagramme)",
            "<strong>5-Tage-Wettervorhersage</strong> (Registerkarte Vorhersage)",
        ],
        "pro_billing": [
            "Auf iPhone und iPad werden Käufe über den Apple App Store abgewickelt.",
            "Zum Wiederherstellen auf einem neuen Gerät App öffnen und <em>Käufe wiederherstellen</em> tippen (gleiche Apple-ID).",
            'Erstattungen verwaltet Apple — siehe <a href="{apple}" target="_blank" rel="noopener">Problem melden</a>.',
        ],
        "privacy_q": "Datenschutz",
        "privacy_a": "WXStation Connect erhebt keine personenbezogenen Daten. Ihr API-Schlüssel bleibt auf dem Gerät. Siehe unsere",
        "privacy_link": "Datenschutzerklärung",
        "links_q": "Nützliche Links",
        "link_privacy": "Datenschutzerklärung",
        "link_api": "API-Schlüssel-Anleitung",
        "link_wu": "Weather Underground",
    },
    "fr-FR": {
        "title": "Assistance (fr-FR)",
        "need_help": "Besoin d'aide ? Contactez-nous par e-mail. Nous répondons généralement sous quelques jours ouvrables.",
        "card": (
            "WXStation Connect est une application pour iPhone et iPad qui permet de consulter vos stations météo "
            "Weather Underground (PWS) — conditions actuelles, historique, graphiques, prévisions, qualité de l'air, "
            "phase lunaire, widgets et plus. Une version Android est également disponible. Développée par "
            "<strong>Castellano Software</strong> ; cette app <strong>n'est pas affiliée, approuvée ni sponsorisée par</strong> "
            "Weather Underground ou The Weather Company."
        ),
        "contact": "Contact",
        "contact_body": "Indiquez le modèle de l'appareil, la version du système (iOS / Android), la version de l'app et une brève description du problème. Les captures d'écran aident.",
        "faq": "Questions fréquentes",
        "api_q": "Comment configurer ma clé API Weather Underground ?",
        "api_a": "L'application nécessite une clé API PWS de votre compte Weather Underground. Guide pas à pas :",
        "api_link": "guide manual-api-key",
        "nodata_q": "L'app n'affiche pas de données / « -- »",
        "nodata": [
            "Vérifiez que la clé API est valide et liée à votre station sur Weather Underground.",
            "Assurez-vous que l'ID de station est correct dans les Réglages.",
            "Confirmez que la station est en ligne et envoie des données sur wunderground.com.",
            "Vérifiez votre connexion Internet.",
        ],
        "widgets_q": "Les widgets ne se mettent pas à jour",
        "widgets": [
            "<strong>iOS :</strong> les widgets se rafraîchissent selon le système ; utilisez le bouton d'actualisation du widget ou ouvrez l'app.",
            "<strong>Android :</strong> désactivez les restrictions de batterie pour WXStation Connect ; certains fabricants limitent l'arrière-plan.",
            "Retirez et rajoutez le widget après un changement de station ou de clé API.",
        ],
        "pro_q": "WXStation Pro (achat unique)",
        "pro_intro": "WXStation Pro est un <strong>achat unique</strong> (sans abonnement). Ajouter plusieurs stations est <strong>gratuit pour tous</strong> — Pro n'est pas requis pour enregistrer ou changer de station.",
        "pro_unlocks": "Pro débloque :",
        "pro_features": [
            "<strong>Thèmes exclusifs</strong> de l'app (schémas de couleurs Pro clair et sombre)",
            "<strong>Historique étendu</strong> (analyse historique complète)",
            "<strong>Graphiques quotidiens interactifs</strong> (onglet Graphiques)",
            "<strong>Prévisions sur 5 jours</strong> (onglet Prévisions)",
        ],
        "pro_billing": [
            "Sur iPhone et iPad, les achats sont traités par l'App Store d'Apple.",
            "Pour restaurer sur un nouvel appareil, ouvrez l'app et appuyez sur <em>Restaurer les achats</em> (même Apple ID).",
            'Les remboursements sont gérés par Apple — voir <a href="{apple}" target="_blank" rel="noopener">Signaler un problème</a>.',
        ],
        "privacy_q": "Confidentialité et données",
        "privacy_a": "WXStation Connect ne collecte pas de données personnelles. Votre clé API reste sur l'appareil. Consultez notre",
        "privacy_link": "Politique de confidentialité",
        "links_q": "Liens utiles",
        "link_privacy": "Politique de confidentialité",
        "link_api": "Guide de configuration de la clé API",
        "link_wu": "Weather Underground",
    },
    "it-IT": {
        "title": "Supporto (it-IT)",
        "need_help": "Serve aiuto? Contattaci via e-mail. Di solito rispondiamo entro pochi giorni lavorativi.",
        "card": (
            "WXStation Connect è un'app per iPhone e iPad per monitorare le tue stazioni meteorologiche Weather Underground (PWS) — "
            "condizioni attuali, storico, grafici, previsioni, qualità dell'aria, fase lunare, widget e altro. "
            "È disponibile anche una versione Android. Sviluppata da <strong>Castellano Software</strong>; "
            "questa app <strong>non è affiliata, approvata né sponsorizzata da</strong> Weather Underground o The Weather Company."
        ),
        "contact": "Contatto",
        "contact_body": "Indica modello del dispositivo, versione del sistema (iOS / Android), versione dell'app e una breve descrizione del problema. Gli screenshot aiutano.",
        "faq": "Domande frequenti",
        "api_q": "Come configuro la chiave API di Weather Underground?",
        "api_a": "L'app richiede una chiave API PWS dal tuo account Weather Underground. Guida passo passo:",
        "api_link": "guida manual-api-key",
        "nodata_q": "L'app non mostra dati / «--»",
        "nodata": [
            "Verifica che la chiave API sia valida e collegata alla stazione su Weather Underground.",
            "Assicurati che l'ID stazione sia corretto nelle Impostazioni.",
            "Conferma che la stazione sia online e carichi dati su wunderground.com.",
            "Controlla la connessione Internet.",
        ],
        "widgets_q": "I widget non si aggiornano",
        "widgets": [
            "<strong>iOS:</strong> i widget si aggiornano secondo il sistema; usa il pulsante di aggiornamento sul widget o apri l'app.",
            "<strong>Android:</strong> disattiva le restrizioni batteria per WXStation Connect; alcuni produttori limitano il lavoro in background.",
            "Rimuovi e aggiungi di nuovo il widget dopo aver cambiato stazione o chiave API.",
        ],
        "pro_q": "WXStation Pro (acquisto una tantum)",
        "pro_intro": "WXStation Pro è un <strong>acquisto una tantum</strong> (nessun abbonamento). Aggiungere più stazioni è <strong>gratuito per tutti</strong> — non serve Pro per salvare o cambiare stazione.",
        "pro_unlocks": "Pro sblocca:",
        "pro_features": [
            "<strong>Temi esclusivi</strong> dell'app (schemi colore Pro chiaro e scuro)",
            "<strong>Storico esteso</strong> (analisi storica completa)",
            "<strong>Grafici giornalieri interattivi</strong> (scheda Grafici)",
            "<strong>Previsioni a 5 giorni</strong> (scheda Previsioni)",
        ],
        "pro_billing": [
            "Su iPhone e iPad gli acquisti sono gestiti dall'App Store di Apple.",
            "Per ripristinare su un nuovo dispositivo, apri l'app e tocca <em>Ripristina acquisti</em> (stesso Apple ID).",
            'I rimborsi sono gestiti da Apple — vedi <a href="{apple}" target="_blank" rel="noopener">Segnala un problema</a>.',
        ],
        "privacy_q": "Privacy e dati",
        "privacy_a": "WXStation Connect non raccoglie dati personali. La chiave API resta sul dispositivo. Consulta la nostra",
        "privacy_link": "Informativa sulla privacy",
        "links_q": "Link utili",
        "link_privacy": "Informativa sulla privacy",
        "link_api": "Guida configurazione chiave API",
        "link_wu": "Weather Underground",
    },
    "nb-NO": {
        "title": "Support (nb-NO)",
        "need_help": "Trenger du hjelp? Kontakt oss på e-post. Vi svarer vanligvis innen noen virkedager.",
        "card": (
            "WXStation Connect er en iPhone- og iPad-app som lar deg følge med på Weather Underground (PWS)-stasjonene dine — "
            "aktuelle forhold, historikk, grafer, prognose, luftkvalitet, månefase, widgeter og mer. En Android-versjon finnes også. "
            "Utviklet av <strong>Castellano Software</strong>; denne appen er <strong>ikke tilknyttet, godkjent eller sponset av</strong> "
            "Weather Underground eller The Weather Company."
        ),
        "contact": "Kontakt",
        "contact_body": "Oppgi enhetsmodell, OS-versjon (iOS / Android), appversjon og en kort beskrivelse av problemet. Skjermbilder hjelper.",
        "faq": "Ofte stilte spørsmål",
        "api_q": "Hvordan setter jeg opp Weather Underground API-nøkkelen?",
        "api_a": "Appen trenger en PWS API-nøkkel fra Weather Underground-kontoen din. Steg-for-steg-guide:",
        "api_link": "manual-api-key guide",
        "nodata_q": "Appen viser ingen data / «--»",
        "nodata": [
            "Sjekk at API-nøkkelen er gyldig og knyttet til stasjonen i Weather Underground.",
            "Kontroller at stasjons-ID er riktig under Innstillinger.",
            "Bekreft at stasjonen er online og laster opp data på wunderground.com.",
            "Sjekk internettforbindelsen.",
        ],
        "widgets_q": "Widgeter oppdateres ikke",
        "widgets": [
            "<strong>iOS:</strong> widgeter oppdateres etter systemets plan; bruk oppdateringsknappen på widgeten eller åpne appen.",
            "<strong>Android:</strong> deaktiver batteribegrensninger for WXStation Connect; noen produsenter begrenser bakgrunnsarbeid.",
            "Fjern og legg til widgeten på nytt etter endring av stasjon eller API-nøkkel.",
        ],
        "pro_q": "WXStation Pro (engangskjøp)",
        "pro_intro": "WXStation Pro er et <strong>engangskjøp</strong> (ikke abonnement). Å legge til flere stasjoner er <strong>gratis for alle</strong> — du trenger ikke Pro for å lagre eller bytte stasjon.",
        "pro_unlocks": "Pro låser opp:",
        "pro_features": [
            "<strong>Eksklusive app-temaer</strong> (lyse og mørke Pro-fargeskjemaer)",
            "<strong>Utvidet historikk</strong> (full historisk analyse)",
            "<strong>Interaktive daglige grafer</strong> (fanen Grafer)",
            "<strong>5-dagers værprognose</strong> (fanen Prognose)",
        ],
        "pro_billing": [
            "På iPhone og iPad behandles kjøp av Apple App Store.",
            "For å gjenopprette på en ny enhet, åpne appen og trykk <em>Gjenopprett kjøp</em> (samme Apple ID).",
            'Refusjoner håndteres av Apple — se <a href="{apple}" target="_blank" rel="noopener">Rapporter et problem</a>.',
        ],
        "privacy_q": "Personvern og data",
        "privacy_a": "WXStation Connect samler ikke inn personopplysninger. API-nøkkelen forblir på enheten. Se vår",
        "privacy_link": "Personvernerklæring",
        "links_q": "Nyttige lenker",
        "link_privacy": "Personvernerklæring",
        "link_api": "Veiledning for API-nøkkel",
        "link_wu": "Weather Underground",
    },
    "nl-NL": {
        "title": "Ondersteuning (nl-NL)",
        "need_help": "Hulp nodig? Neem per e-mail contact met ons op. We reageren meestal binnen en paar werkdagen.",
        "card": (
            "WXStation Connect is een iPhone- en iPad-app waarmee u uw Weather Underground (PWS)-stations kunt volgen — "
            "actuele omstandigheden, geschiedenis, grafieken, voorspelling, luchtkwaliteit, maanfase, widgets en meer. "
            "Er is ook een Android-versie. Ontwikkeld door <strong>Castellano Software</strong>; deze app is "
            "<strong>niet gelieerd aan, goedgekeurd door of gesponsord door</strong> Weather Underground of The Weather Company."
        ),
        "contact": "Contact",
        "contact_body": "Vermeld apparaatmodel, OS-versie (iOS / Android), app-versie en een korte probleembeschrijving. Screenshots helpen.",
        "faq": "Veelgestelde vragen",
        "api_q": "Hoe stel ik mijn Weather Underground API-sleutel in?",
        "api_a": "De app heeft een PWS API-sleutel van uw Weather Underground-account nodig. Stapsgewijze handleiding:",
        "api_link": "manual-api-key handleiding",
        "nodata_q": "De app toont geen gegevens / «--»",
        "nodata": [
            "Controleer of de API-sleutel geldig is en gekoppeld aan uw station in Weather Underground.",
            "Zorg dat het station-ID correct is in Instellingen.",
            "Bevestig dat het station online is en gegevens uploadt op wunderground.com.",
            "Controleer uw internetverbinding.",
        ],
        "widgets_q": "Widgets worden niet bijgewerkt",
        "widgets": [
            "<strong>iOS:</strong> widgets vernieuwen volgens het systeem; gebruik de vernieuwknop op de widget of open de app.",
            "<strong>Android:</strong> schakel batterijbeperkingen uit voor WXStation Connect; sommige fabrikanten beperken achtergrondwerk.",
            "Verwijder en voeg de widget opnieuw toe na wijziging van station of API-sleutel.",
        ],
        "pro_q": "WXStation Pro (eenmalige aankoop)",
        "pro_intro": "WXStation Pro is een <strong>eenmalige aankoop</strong> (geen abonnement). Meerdere stations toevoegen is <strong>gratis voor iedereen</strong> — Pro is niet nodig om stations op te slaan of te wisselen.",
        "pro_unlocks": "Pro ontgrendelt:",
        "pro_features": [
            "<strong>Exclusieve app-thema's</strong> (lichte en donkere Pro-kleurenschema's)",
            "<strong>Uitgebreide geschiedenis</strong> (volledige historische analyse)",
            "<strong>Interactieve dagelijkse grafieken</strong> (tabblad Grafieken)",
            "<strong>5-daagse weersvoorspelling</strong> (tabblad Voorspelling)",
        ],
        "pro_billing": [
            "Op iPhone en iPad worden aankopen verwerkt door de Apple App Store.",
            "Om te herstellen op een nieuw apparaat, open de app en tik op <em>Aankopen herstellen</em> (zelfde Apple ID).",
            'Terugbetalingen worden door Apple afgehandeld — zie <a href="{apple}" target="_blank" rel="noopener">Meld een probleem</a>.',
        ],
        "privacy_q": "Privacy en gegevens",
        "privacy_a": "WXStation Connect verzamelt geen persoonsgegevens. Uw API-sleutel blijft op het apparaat. Zie ons",
        "privacy_link": "Privacybeleid",
        "links_q": "Handige links",
        "link_privacy": "Privacybeleid",
        "link_api": "Handleiding API-sleutel",
        "link_wu": "Weather Underground",
    },
    "pl-PL": {
        "title": "Wsparcie (pl-PL)",
        "need_help": "Potrzebujesz pomocy? Napisz do nas e-mailem. Zwykle odpowiadamy w ciągu kilku dni roboczych.",
        "card": (
            "WXStation Connect to aplikacja na iPhone i iPad do monitorowania stacji Weather Underground (PWS) — "
            "aktualne warunki, historia, wykresy, prognoza, jakość powietrza, faza Księżyca, widżety i więcej. "
            "Dostępna jest też wersja na Androida. Opracowana przez <strong>Castellano Software</strong>; "
            "ta aplikacja <strong>nie jest powiązana, zatwierdzona ani sponsorowana przez</strong> Weather Underground ani The Weather Company."
        ),
        "contact": "Kontakt",
        "contact_body": "Podaj model urządzenia, wersję systemu (iOS / Android), wersję aplikacji i krótki opis problemu. Zrzuty ekranu pomagają.",
        "faq": "Często zadawane pytania",
        "api_q": "Jak skonfigurować klucz API Weather Underground?",
        "api_a": "Aplikacja wymaga klucza PWS API z konta Weather Underground. Przewodnik krok po kroku:",
        "api_link": "przewodnik manual-api-key",
        "nodata_q": "Aplikacja nie pokazuje danych / «--»",
        "nodata": [
            "Sprawdź, czy klucz API jest ważny i powiązany ze stacją w Weather Underground.",
            "Upewnij się, że ID stacji jest poprawne w Ustawieniach.",
            "Potwierdź, że stacja jest online i przesyła dane na wunderground.com.",
            "Sprawdź połączenie internetowe.",
        ],
        "widgets_q": "Widżety się nie aktualizują",
        "widgets": [
            "<strong>iOS:</strong> widżety odświeżają się według harmonogramu systemu; użyj przycisku odświeżania na widżecie lub otwórz aplikację.",
            "<strong>Android:</strong> wyłącz ograniczenia baterii dla WXStation Connect; niektórzy producenci ograniczają pracę w tle.",
            "Usuń i dodaj widżet ponownie po zmianie stacji lub klucza API.",
        ],
        "pro_q": "WXStation Pro (jednorazowy zakup)",
        "pro_intro": "WXStation Pro to <strong>jednorazowy zakup</strong> (bez subskrypcji). Dodawanie wielu stacji jest <strong>bezpłatne dla wszystkich</strong> — Pro nie jest potrzebne do zapisywania ani przełączania stacji.",
        "pro_unlocks": "Pro odblokowuje:",
        "pro_features": [
            "<strong>Ekskluzywne motywy</strong> aplikacji (jasne i ciemne schematy Pro)",
            "<strong>Rozszerzona historia</strong> (pełna analiza historyczna)",
            "<strong>Interaktywne wykresy dzienne</strong> (zakładka Wykresy)",
            "<strong>5-dniowa prognoza pogody</strong> (zakładka Prognoza)",
        ],
        "pro_billing": [
            "Na iPhonie i iPadzie zakupy obsługuje Apple App Store.",
            "Aby przywrócić na nowym urządzeniu, otwórz aplikację i dotknij <em>Przywróć zakupy</em> (to samo Apple ID).",
            'Zwroty obsługuje Apple — zobacz <a href="{apple}" target="_blank" rel="noopener">Zgłoś problem</a>.',
        ],
        "privacy_q": "Prywatność i dane",
        "privacy_a": "WXStation Connect nie zbiera danych osobowych. Klucz API pozostaje na urządzeniu. Zobacz naszą",
        "privacy_link": "Politykę prywatności",
        "links_q": "Przydatne linki",
        "link_privacy": "Polityka prywatności",
        "link_api": "Instrukcja konfiguracji klucza API",
        "link_wu": "Weather Underground",
    },
    "pt-PT": {
        "title": "Suporte (pt-PT)",
        "need_help": "Precisa de ajuda? Contacte-nos por e-mail. Respondemos normalmente em poucos dias úteis.",
        "card": (
            "WXStation Connect é uma app para iPhone e iPad que permite consultar as suas estações meteorológicas "
            "Weather Underground (PWS) — condições atuais, histórico, gráficos, previsão, qualidade do ar, fase lunar, "
            "widgets e mais. Também existe uma versão para Android. Desenvolvida por <strong>Castellano Software</strong>; "
            "esta app <strong>não está afiliada, apoiada nem patrocinada por</strong> Weather Underground ou The Weather Company."
        ),
        "contact": "Contacto",
        "contact_body": "Indique o modelo do dispositivo, versão do sistema (iOS / Android), versão da app e uma breve descrição do problema. Capturas de ecrã ajudam.",
        "faq": "Perguntas frequentes",
        "api_q": "Como configuro a chave API do Weather Underground?",
        "api_a": "A app precisa de uma chave API PWS da sua conta Weather Underground. Guia passo a passo:",
        "api_link": "guia manual-api-key",
        "nodata_q": "A app não mostra dados / «--»",
        "nodata": [
            "Verifique se a chave API é válida e está ligada à estação no Weather Underground.",
            "Confirme que o ID da estação está correto nas Definições.",
            "Confirme que a estação está online e a enviar dados em wunderground.com.",
            "Verifique a ligação à Internet.",
        ],
        "widgets_q": "Os widgets não atualizam",
        "widgets": [
            "<strong>iOS:</strong> os widgets atualizam-se conforme o sistema; use o botão de atualização no widget ou abra a app.",
            "<strong>Android:</strong> desative restrições de bateria para WXStation Connect; alguns fabricantes limitam o trabalho em segundo plano.",
            "Remova e volte a adicionar o widget após alterar estação ou chave API.",
        ],
        "pro_q": "WXStation Pro (compra única)",
        "pro_intro": "WXStation Pro é uma <strong>compra única</strong> (sem subscrição). Adicionar várias estações é <strong>gratuito para todos</strong> — não precisa de Pro para guardar ou mudar de estação.",
        "pro_unlocks": "O Pro desbloqueia:",
        "pro_features": [
            "<strong>Temas exclusivos</strong> da app (esquemas de cor Pro claro e escuro)",
            "<strong>Histórico alargado</strong> (análise histórica completa)",
            "<strong>Gráficos diários interativos</strong> (separador Gráficos)",
            "<strong>Previsão meteorológica a 5 dias</strong> (separador Previsão)",
        ],
        "pro_billing": [
            "No iPhone e iPad, as compras são processadas pela App Store da Apple.",
            "Para restaurar num novo dispositivo, abra a app e toque em <em>Restaurar compras</em> (mesmo Apple ID).",
            'Reembolsos são geridos pela Apple — consulte <a href="{apple}" target="_blank" rel="noopener">Comunicar um problema</a>.',
        ],
        "privacy_q": "Privacidade e dados",
        "privacy_a": "WXStation Connect não recolhe dados pessoais. A chave API permanece no dispositivo. Consulte a nossa",
        "privacy_link": "Política de Privacidade",
        "links_q": "Ligações úteis",
        "link_privacy": "Política de Privacidade",
        "link_api": "Guia de configuração da chave API",
        "link_wu": "Weather Underground",
    },
    "sv-SE": {
        "title": "Support (sv-SE)",
        "need_help": "Behöver du hjälp? Kontakta oss via e-post. Vi svarar vanligtvis inom några arbetsdagar.",
        "card": (
            "WXStation Connect är en iPhone- och iPad-app för att följa dina Weather Underground (PWS)-stationer — "
            "aktuella förhållanden, historik, diagram, prognos, luftkvalitet, månfas, widgetar och mer. "
            "En Android-version finns också. Utvecklad av <strong>Castellano Software</strong>; denna app är "
            "<strong>inte anknutet till, godkänd av eller sponsrad av</strong> Weather Underground eller The Weather Company."
        ),
        "contact": "Kontakt",
        "contact_body": "Ange enhetsmodell, OS-version (iOS / Android), appversion och en kort problembeskrivning. Skärmdumpar hjälper.",
        "faq": "Vanliga frågor",
        "api_q": "Hur konfigurerar jag min Weather Underground API-nyckel?",
        "api_a": "Appen behöver en PWS API-nyckel från ditt Weather Underground-konto. Steg-för-steg-guide:",
        "api_link": "manual-api-key guide",
        "nodata_q": "Appen visar ingen data / «--»",
        "nodata": [
            "Kontrollera att API-nyckeln är giltig och kopplad till din station i Weather Underground.",
            "Se till att stations-ID är korrekt i Inställningar.",
            "Bekräfta att stationen är online och laddar upp data på wunderground.com.",
            "Kontrollera internetanslutningen.",
        ],
        "widgets_q": "Widgetar uppdateras inte",
        "widgets": [
            "<strong>iOS:</strong> widgetar uppdateras enligt systemets schema; använd uppdateringsknappen på widgeten eller öppna appen.",
            "<strong>Android:</strong> inaktivera batteribegränsningar för WXStation Connect; vissa tillverkare begränsar bakgrundsarbete.",
            "Ta bort och lägg till widgeten igen efter byte av station eller API-nyckel.",
        ],
        "pro_q": "WXStation Pro (engångsköp)",
        "pro_intro": "WXStation Pro är ett <strong>engångsköp</strong> (ingen prenumeration). Att lägga till flera stationer är <strong>gratis för alla</strong> — du behöver inte Pro för att spara eller byta station.",
        "pro_unlocks": "Pro låser upp:",
        "pro_features": [
            "<strong>Exklusiva app-teman</strong> (ljusa och mörka Pro-färgscheman)",
            "<strong>Utökad historik</strong> (fullständig historisk analys)",
            "<strong>Interaktiva dagliga diagram</strong> (fliken Diagram)",
            "<strong>5-dagars väderprognos</strong> (fliken Prognos)",
        ],
        "pro_billing": [
            "På iPhone och iPad hanteras köp av Apple App Store.",
            "För att återställa på en ny enhet, öppna appen och tryck <em>Återställ köp</em> (samma Apple ID).",
            'Återbetalningar hanteras av Apple — se <a href="{apple}" target="_blank" rel="noopener">Rapportera ett problem</a>.',
        ],
        "privacy_q": "Integritet och data",
        "privacy_a": "WXStation Connect samlar inte in personuppgifter. Din API-nyckel stannar på enheten. Se vår",
        "privacy_link": "Integritetspolicy",
        "links_q": "Användbara länkar",
        "link_privacy": "Integritetspolicy",
        "link_api": "Guide för API-nyckel",
        "link_wu": "Weather Underground",
    },
    "tr-TR": {
        "title": "Destek (tr-TR)",
        "need_help": "Yardıma mı ihtiyacınız var? Bize e-posta ile ulaşın. Genellikle birkaç iş günü içinde yanıtlarız.",
        "card": (
            "WXStation Connect, Weather Underground (PWS) istasyonlarınızı izlemenizi sağlayan bir iPhone ve iPad uygulamasıdır — "
            "güncel koşullar, geçmiş, grafikler, tahmin, hava kalitesi, ay evresi, widget'lar ve daha fazlası. "
            "Android sürümü de mevcuttur. <strong>Castellano Software</strong> tarafından geliştirilmiştir; "
            "bu uygulama Weather Underground veya The Weather Company ile <strong>bağlantılı, onaylı veya desteklenmiş değildir</strong>."
        ),
        "contact": "İletişim",
        "contact_body": "Cihaz modeli, işletim sistemi sürümü (iOS / Android), uygulama sürümü ve sorunun kısa açıklamasını belirtin. Ekran görüntüleri yardımcı olur.",
        "faq": "Sık sorulan sorular",
        "api_q": "Weather Underground API anahtarımı nasıl ayarlarım?",
        "api_a": "Uygulama, Weather Underground hesabınızdan bir PWS API anahtarı gerektirir. Adım adım kılavuz:",
        "api_link": "manual-api-key kılavuzu",
        "nodata_q": "Uygulama veri göstermiyor / «--»",
        "nodata": [
            "API anahtarının geçerli ve Weather Underground'daki istasyonunuza bağlı olduğunu kontrol edin.",
            "Ayarlar'da istasyon kimliğinin doğru olduğundan emin olun.",
            "İstasyonun çevrimiçi olduğunu ve wunderground.com'a veri yüklediğini doğrulayın.",
            "İnternet bağlantınızı kontrol edin.",
        ],
        "widgets_q": "Widget'lar güncellenmiyor",
        "widgets": [
            "<strong>iOS:</strong> widget'lar sistem planına göre yenilenir; widget'taki yenile düğmesini kullanın veya uygulamayı açın.",
            "<strong>Android:</strong> WXStation Connect için pil kısıtlamalarını devre dışı bırakın; bazı üreticiler arka plan çalışmasını sınırlar.",
            "İstasyon veya API anahtarı değiştirdikten sonra widget'ı kaldırıp yeniden ekleyin.",
        ],
        "pro_q": "WXStation Pro (tek seferlik satın alma)",
        "pro_intro": "WXStation Pro <strong>tek seferlik bir satın almadır</strong> (abonelik yok). Birden fazla istasyon eklemek <strong>herkes için ücretsizdir</strong> — istasyon kaydetmek veya değiştirmek için Pro gerekmez.",
        "pro_unlocks": "Pro şunları açar:",
        "pro_features": [
            "<strong>Özel uygulama temaları</strong> (açık ve koyu Pro renk şemaları)",
            "<strong>Genişletilmiş geçmiş</strong> (tam tarihsel analiz)",
            "<strong>Etkileşimli günlük grafikler</strong> (Grafikler sekmesi)",
            "<strong>5 günlük hava tahmini</strong> (Tahmin sekmesi)",
        ],
        "pro_billing": [
            "iPhone ve iPad'de satın alımlar Apple App Store tarafından işlenir.",
            "Yeni bir cihazda geri yüklemek için uygulamayı açın ve <em>Satın alımları geri yükle</em>'ye dokunun (aynı Apple ID).",
            'İadeler Apple tarafından yönetilir — <a href="{apple}" target="_blank" rel="noopener">Bir sorun bildir</a>.',
        ],
        "privacy_q": "Gizlilik ve veriler",
        "privacy_a": "WXStation Connect kişisel veri toplamaz. API anahtarınız cihazınızda kalır. Bkz.",
        "privacy_link": "Gizlilik Politikası",
        "links_q": "Faydalı bağlantılar",
        "link_privacy": "Gizlilik Politikası",
        "link_api": "API anahtarı kurulum kılavuzu",
        "link_wu": "Weather Underground",
    },
}

CSS = """    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Arial, sans-serif;
      background: #0f172a;
      color: #cbd5e1;
      line-height: 1.7;
    }

    header {
      background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #2d1f6e 100%);
      border-bottom: 1px solid rgba(102, 126, 234, 0.3);
      padding: 36px 24px 28px;
      text-align: center;
    }

    header h1 {
      font-size: clamp(1.3rem, 4vw, 1.9rem);
      color: #ffffff;
      font-weight: 700;
      letter-spacing: -.3px;
    }

    header .subtitle {
      margin-top: 6px;
      color: #94a3b8;
      font-size: .9rem;
    }

    main {
      max-width: 860px;
      margin: 0 auto;
      padding: 36px 24px 80px;
    }

    .card {
      background: #1e293b;
      border: 1px solid rgba(102, 126, 234, 0.25);
      border-left: 4px solid #667eea;
      border-radius: 10px;
      padding: 18px 22px;
      margin-bottom: 32px;
      color: #e2e8f0;
      font-size: .95rem;
    }

    .contact-box {
      background: linear-gradient(135deg, rgba(102, 126, 234, 0.15), rgba(45, 31, 110, 0.25));
      border: 1px solid rgba(102, 126, 234, 0.35);
      border-radius: 10px;
      padding: 22px 24px;
      margin-bottom: 36px;
      text-align: center;
    }

    .contact-box a.email {
      display: inline-block;
      margin-top: 10px;
      background: #667eea;
      color: #fff;
      text-decoration: none;
      padding: 10px 22px;
      border-radius: 8px;
      font-weight: 600;
      font-size: .95rem;
      transition: background .2s;
    }

    .contact-box a.email:hover {
      background: #5a6fd6;
      text-decoration: none;
    }

    nav {
      background: #1e293b;
      border: 1px solid rgba(102, 126, 234, 0.15);
      border-radius: 10px;
      padding: 16px 20px;
      margin-bottom: 36px;
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    nav a {
      background: rgba(102, 126, 234, 0.12);
      border: 1px solid rgba(102, 126, 234, 0.25);
      color: #a5b4fc;
      text-decoration: none;
      padding: 5px 12px;
      border-radius: 20px;
      font-size: .85rem;
      white-space: nowrap;
      transition: background .2s;
    }

    nav a:hover {
      background: rgba(102, 126, 234, 0.3);
    }

    h2 {
      margin-top: 40px;
      margin-bottom: 16px;
      padding-left: 12px;
      border-left: 4px solid #667eea;
      color: #e2e8f0;
      font-size: 1.15rem;
    }

    h3 {
      margin-top: 22px;
      margin-bottom: 8px;
      color: #a5b4fc;
      font-size: .97rem;
      font-weight: 600;
    }

    p {
      margin-bottom: 12px;
      font-size: .95rem;
    }

    ul {
      padding-left: 20px;
      margin-bottom: 12px;
    }

    ul li {
      margin-bottom: 6px;
      font-size: .95rem;
    }

    .links {
      list-style: none;
      padding-left: 0;
    }

    .links li {
      margin-bottom: 10px;
    }

    .small {
      color: #64748b;
      font-size: .82rem;
      margin-bottom: 24px;
      display: block;
    }

    a {
      color: #818cf8;
      text-decoration: none;
    }

    a:hover {
      text-decoration: underline;
    }

    footer {
      text-align: center;
      padding: 24px;
      font-size: .8rem;
      color: #475569;
      background: #0f172a;
      border-top: 1px solid rgba(102, 126, 234, 0.15);
    }"""


def section(locale_id: str, c: dict) -> str:
    billing = [b.format(apple=APPLE_REPORT) for b in c["pro_billing"]]
    lines = [
        f'    <!-- ═══════════════════ {locale_id} ═══════════════════ -->',
        f'    <h2 id="{locale_id}">{c["title"]}</h2>',
        f'    <div class="card">{c["card"]}</div>',
        f'    <h3>{c["contact"]}</h3>',
        f'    <p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>',
        f'    <p>{c["contact_body"]}</p>',
        f'    <h3>{c["faq"]}</h3>',
        f'    <h3>{c["api_q"]}</h3>',
        f'    <p>{c["api_a"]} <a href="{API_GUIDE}" target="_blank" rel="noopener">{c["api_link"]}</a>.</p>',
        f'    <h3>{c["nodata_q"]}</h3>',
        "    <ul>",
    ]
    lines.extend(f"      <li>{item}</li>" for item in c["nodata"])
    lines.extend([
        "    </ul>",
        f'    <h3>{c["widgets_q"]}</h3>',
        "    <ul>",
    ])
    lines.extend(f"      <li>{item}</li>" for item in c["widgets"])
    lines.extend([
        "    </ul>",
        f'    <h3>{c["pro_q"]}</h3>',
        f'    <p>{c["pro_intro"]}</p>',
        f'    <p>{c["pro_unlocks"]}</p>',
        "    <ul>",
    ])
    lines.extend(f"      <li>{item}</li>" for item in c["pro_features"])
    lines.extend([
        "    </ul>",
        "    <ul>",
    ])
    lines.extend(f"      <li>{item}</li>" for item in billing)
    lines.extend([
        "    </ul>",
        f'    <h3>{c["privacy_q"]}</h3>',
        f'    <p>{c["privacy_a"]} <a href="{PRIVACY}" target="_blank" rel="noopener">{c["privacy_link"]}</a>.</p>',
        f'    <h3>{c["links_q"]}</h3>',
        "    <ul class=\"links\">",
        f'      <li><a href="{PRIVACY}" target="_blank" rel="noopener">{c["link_privacy"]}</a></li>',
        f'      <li><a href="{API_GUIDE}" target="_blank" rel="noopener">{c["link_api"]}</a></li>',
        f'      <li><a href="{WU}" target="_blank" rel="noopener">{c["link_wu"]}</a></li>',
        "    </ul>",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    nav = "\n".join(f'      <a href="#{lid}">{label}</a>' for lid, label in LOCALES)
    body = "\n".join(section(lid, CONTENT[lid]) for lid, _ in LOCALES)

    html = f"""<!doctype html>
<html lang="en">

<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Support | WXStation Connect</title>
  <style>
{CSS}
  </style>
</head>

<body>
  <header>
    <h1>WXStation Connect – Support</h1>
    <p class="subtitle">Weather Underground personal weather station companion · by Castellano Software</p>
  </header>

  <main>
    <span class="small">Last update: 2026-06-17</span>

    <div class="contact-box">
      <p><strong>Need help?</strong> Contact us by email. We usually reply within a few business days.</p>
      <a class="email" href="mailto:{EMAIL}?subject=WXStation%20Connect%20Support">{EMAIL}</a>
    </div>

    <h2>Languages</h2>
    <nav>
{nav}
    </nav>

{body}  </main>

  <footer>
    &copy; 2026 Castellano Software &middot; WXStation Connect
  </footer>
</body>

</html>
"""
    out = Path(__file__).resolve().parents[1] / "docs" / "support-wxstation.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
