"""Internationalization system for MountMonitor. Bilingual FR/EN."""

import locale

_current_lang = "en"

# Translation dictionary: key -> {en: ..., fr: ...}
TX = {
    # Main window
    "loop_time": {"en": "Loop time", "fr": "Temps de boucle", "nl": "Lustijd"},
    "open_log_title": {"en": "Open log file", "fr": "Ouvrir un fichier log",
                       "nl": "Logbestand openen"},
    "open_log_filter": {"en": "Data files (*.dat);;All files (*)",
                        "fr": "Fichiers de données (*.dat);;Tous les fichiers (*)",
                        "nl": "Gegevensbestanden (*.dat);;Alle bestanden (*)"},
    "app_title": {"en": "MountMonitor", "fr": "MountMonitor", "nl": "MountMonitor"},
    "menu_file": {"en": "File", "fr": "Fichier", "nl": "Bestand"},
    "menu_view": {"en": "View", "fr": "Affichage", "nl": "Beeld"},
    "menu_reset": {"en": "Reset", "fr": "Réinitialiser", "nl": "Resetten"},
    "menu_help": {"en": "Help", "fr": "Aide", "nl": "Help"},
    "menu_language": {"en": "Language", "fr": "Langue", "nl": "Taal"},
    "pref_ra_degrees": {
        "en": "Show right ascension in degrees rather than hours",
        "fr": "Afficher l'ascension droite en degrés plutôt qu'en heures",
        "nl": "De rechte klimming in graden tonen in plaats van in uren"},
    "mount_alert_disable": {
        "en": "This window can be switched off in Settings > Miscellaneous.",
        "fr": "Cette fenêtre peut être désactivée dans Paramètres > Divers.",
        "nl": "Dit venster kan worden uitgeschakeld in Instellingen > Overig."},
    "pref_alert_popup": {
        "en": "Show an alert window when a mount setting is wrong",
        "fr": "Afficher une fenêtre d'alerte quand un réglage de la monture est faux",
        "nl": "Een waarschuwingsvenster tonen als een instelling van de montering fout is"},
    "pref_check_interval": {"en": "Check again every", "fr": "Revérifier toutes les",
                            "nl": "Opnieuw controleren elke"},
    "sei_pas_de_port": {
        "en": "Seismometer enabled but no serial port chosen (Settings > Auxiliary).",
        "fr": "Sismomètre activé mais aucun port série choisi (Paramètres > Auxiliaire).",
        "nl": "Seismometer ingeschakeld maar geen seriële poort gekozen (Instellingen > Hulpapparatuur)."},
    "sei_echec": {
        "en": "Seismometer: cannot open {port} ({e}). Is another program (JamaSeis?) using it?",
        "fr": "Sismomètre : impossible d'ouvrir {port} ({e}). Un autre programme (JamaSeis ?) l'utilise-t-il ?",
        "nl": "Seismometer: kan {port} niet openen ({e}). Gebruikt een ander programma (JamaSeis?) de poort?"},
    "sei_demarre": {"en": "Seismometer reading {port} at {baud} baud.",
                    "fr": "Sismomètre : lecture de {port} à {baud} bauds.",
                    "nl": "Seismometer leest {port} op {baud} baud."},
    "sei_muet": {
        "en": "Seismometer: no value received from {port} in 15 s. Check the port, the baud rate, and that the device sends one number per line.",
        "fr": "Sismomètre : aucune valeur reçue de {port} en 15 s. Vérifier le port, la vitesse (bauds) et que l'appareil envoie un nombre par ligne.",
        "nl": "Seismometer: geen waarde ontvangen van {port} in 15 s. Controleer de poort, de baudrate en of het apparaat één getal per regel stuurt."},
    "tt_ra_degrees": {
        "en": "Hours: RA shown as h:m:s, its deviations, sigma and tolerance in seconds of time (s). Degrees: RA in degrees, all of them in arcseconds of RA (15 times larger). Applied at once.",
        "fr": "Heures : AD en h:m:s, ses écarts, son sigma et sa tolérance en secondes de temps (s). Degrés : AD en degrés, tout cela en secondes d'arc d'AD (15 fois plus). Appliqué aussitôt.",
        "nl": "Uren: RA als u:m:s, afwijkingen, sigma en tolerantie in tijdseconden (s). Graden: RA in graden, dat alles in boogseconden RA (15 keer groter). Direct toegepast."},
    "poller_ascom_cache": {
        "en": "The ASCOM driver repeats cached positions: repeats are skipped, the real sampling rate is the driver's refresh rate",
        "fr": "Le pilote ASCOM répète des positions en cache : les répétitions sont ignorées, la vraie cadence est celle du rafraîchissement du pilote",
        "nl": "De ASCOM-driver herhaalt posities uit zijn cache: herhalingen worden overgeslagen, de echte bemonstering is de verversing van de driver"},
    "poller_slewing": {"en": "Mount is slewing...", "fr": "La monture pivote...",
                       "nl": "De montering zwenkt..."},
    "poller_settling": {
        "en": "Slew finished: waiting {s} s before recording.",
        "fr": "Rotation terminée : attente de {s} s avant d'enregistrer.",
        "nl": "Zwenken klaar: {s} s wachten voor het registreren."},
    "poller_checks_ok": {
        "en": "Mount settings checked after slew.",
        "fr": "Réglages de la monture vérifiés après la rotation.",
        "nl": "Instellingen van de montering gecontroleerd na de zwenking."},
    "poller_wrong_setup": {"en": "WRONG SET-UP", "fr": "RÉGLAGE INCORRECT",
                           "nl": "ONJUISTE INSTELLING"},

    # Status panel: these lines used to be hard-coded in English, so the
    # log mixed the user's language with English.
    "pan_mount": {"en": "Mount", "fr": "Monture", "nl": "Montering"},
    "pan_firmware": {"en": "Firmware", "fr": "Micrologiciel", "nl": "Firmware"},
    "pan_id": {"en": "ID", "fr": "Identifiant", "nl": "Identificatie"},
    "pan_pier": {"en": "Pier side", "fr": "Côté du pied", "nl": "Zijde van de zuil"},
    "pan_site": {"en": "Site", "fr": "Site", "nl": "Locatie"},
    "pan_elev": {"en": "elev.", "fr": "alt.", "nl": "hoogte"},
    "chk_refraction_ok": {"en": "Refraction: {v}", "fr": "Réfraction : {v}",
                          "nl": "Refractie: {v}"},
    "chk_refraction_ko": {
        "en": "Refraction is '{a}', expected '{e}'",
        "fr": "La réfraction est « {a} », attendu « {e} »",
        "nl": "De refractie is '{a}', verwacht '{e}'"},
    "chk_refraction_simple": {
        "en": "Refraction: {v} (simple check)",
        "fr": "Réfraction : {v} (contrôle simple)",
        "nl": "Refractie: {v} (eenvoudige controle)"},
    "chk_rate_ok": {"en": "Tracking rate set to {v}",
                    "fr": "Vitesse de suivi réglée sur {v}",
                    "nl": "Volgsnelheid ingesteld op {v}"},
    "chk_rate_ko": {
        "en": "Tracking rate is {a}, expected {e}",
        "fr": "La vitesse de suivi est {a}, attendu {e}",
        "nl": "De volgsnelheid is {a}, verwacht {e}"},
    "chk_gps_ok": {"en": "GPS: {v}", "fr": "GPS : {v}", "nl": "Gps: {v}"},
    "chk_gps_ko": {"en": "GPS is '{a}', expected '{e}'", "fr": "Le GPS est « {a} », attendu « {e} »",
                   "nl": "De gps is '{a}', verwacht '{e}'"},
    "chk_dual_ok": {"en": "Dual tracking: {v}", "fr": "Suivi deux axes : {v}",
                    "nl": "Dual tracking: {v}"},
    "chk_dual_ko": {"en": "Dual tracking is '{a}', expected '{e}'",
                    "fr": "Le suivi deux axes est « {a} », attendu « {e} »",
                    "nl": "Dual tracking is '{a}', verwacht '{e}'"},
    "chk_parked": {
        "en": "Mount not tracking: tracking checks skipped.",
        "fr": "La monture ne suit pas : contrôles de suivi ignorés.",
        "nl": "Montering volgt niet: volgcontroles overgeslagen."},
    "chk_header": {"en": "### MOUNT SETTINGS CHECK ###",
                   "fr": "### CONTRÔLE DES RÉGLAGES DE LA MONTURE ###",
                   "nl": "### CONTROLE INSTELLINGEN MONTERING ###"},
    "chk_follow_allowed": {"en": "Follow object: on (allowed with the {e} rate)",
                           "fr": "Suivi d'objet : activé (permis en vitesse {e})",
                           "nl": "Object volgen: aan (toegestaan bij {e} snelheid)"},
    "chk_follow_ok": {"en": "Follow object: off", "fr": "Suivi d'objet : désactivé",
                      "nl": "Object volgen: uit"},
    "chk_follow_ko": {"en": "Follow object is ON (should be off)",
                      "fr": "Le suivi d'objet est ACTIVÉ (devrait être désactivé)",
                      "nl": "Object volgen staat AAN (zou uit moeten staan)"},
    "chk_corr_ok": {"en": "Tracking correction: {v} %", "fr": "Correction de suivi : {v} %",
                    "nl": "Volgcorrectie: {v} %"},
    "chk_corr_ko": {"en": "Tracking correction is {v} % (should be 0.000 %)",
                    "fr": "La correction de suivi est de {v} % (devrait être 0,000 %)",
                    "nl": "Volgcorrectie is {v} % (zou 0,000 % moeten zijn)"},
    "tt_fft_reset": {"en": "Reset the horizontal scale and position",
                     "fr": "Revenir à l'échelle et à la position horizontales d'origine",
                     "nl": "Horizontale schaal en positie herstellen"},
    "fft_seismic_axis": {"en": "Seismic (ADC counts)", "fr": "Sismique (coups ADC)",
                         "nl": "Seismisch (ADC-tellingen)"},
    "chk_prefs_pure_ascom": {
        "en": "Follow object, tracking correction and speed not checked: no ASCOM equivalent (pure ASCOM; tick \"10Micron commands through the ASCOM driver\" in Settings, or connect in LX200 TCP/IP)",
        "fr": "Suivi d'objet, correction et vitesse de suivi non vérifiés : pas d'équivalent ASCOM (ASCOM pur ; cocher « Commandes 10Micron via le pilote ASCOM » dans les Paramètres, ou se connecter en LX200 TCP/IP)",
        "nl": "Object volgen, volgcorrectie en -snelheid niet gecontroleerd: geen ASCOM-equivalent (zuiver ASCOM; vink \"10Micron-commando's via de ASCOM-driver\" aan in Instellingen, of verbind via LX200 TCP/IP)"},
    "pref_ascom_10micron": {
        "en": "10Micron commands through the ASCOM driver",
        "fr": "Commandes 10Micron via le pilote ASCOM",
        "nl": "10Micron-commando's via de ASCOM-driver"},
    "tt_ascom_10micron": {
        "en": "Off (default): pure ASCOM, only standard ASCOM properties are read, so any ASCOM mount can be used safely; temperature, pressure, axis angles, alignment model and the mount preference list are then not read. On: those 10Micron commands are sent through the driver (CommandString), only if the driver is the 10Micron one; the driver may still refuse some unless \"unchecked raw commands\" is allowed in its setup.",
        "fr": "Décoché (par défaut) : ASCOM pur, seules les propriétés ASCOM standard sont lues, ce qui convient à toute monture ASCOM sans risque ; température, pression, angles des axes, modèle d'alignement et liste des préférences de la monture ne sont alors pas lus. Coché : ces commandes 10Micron passent par le pilote (CommandString), seulement si c'est le pilote 10Micron ; il peut encore en refuser certaines si les « unchecked raw commands » ne sont pas autorisées dans sa configuration.",
        "nl": "Uit (standaard): zuiver ASCOM, alleen standaard ASCOM-eigenschappen worden gelezen, zodat elke ASCOM-montering veilig gebruikt kan worden; temperatuur, luchtdruk, ashoeken, uitlijnmodel en de voorkeurenlijst van de montering worden dan niet gelezen. Aan: deze 10Micron-commando's gaan via de driver (CommandString), alleen als het de 10Micron-driver is; de driver kan er nog enkele weigeren als \"unchecked raw commands\" niet is toegestaan in zijn instellingen."},
    "chk_prefs_refused": {
        "en": "Follow object, tracking correction and speed not checked: the ASCOM driver refuses :PRlist# (allow \"unchecked raw commands\" in the 10Micron driver setup, or connect in LX200 TCP/IP)",
        "fr": "Suivi d'objet, correction et vitesse de suivi non vérifiés : le pilote ASCOM refuse :PRlist# (autoriser les « unchecked raw commands » dans la configuration du pilote 10Micron, ou se connecter en LX200 TCP/IP)",
        "nl": "Object volgen, volgcorrectie en -snelheid niet gecontroleerd: de ASCOM-driver weigert :PRlist# (sta \"unchecked raw commands\" toe in de instellingen van de 10Micron-driver, of verbind via LX200 TCP/IP)"},
    "env_none": {"en": "Air: not read yet", "fr": "Air : pas encore lu", "nl": "Lucht: nog niet gelezen"},
    "env_pure_ascom": {"en": "Air: not available in pure ASCOM", "fr": "Air : indisponible en ASCOM pur", "nl": "Lucht: niet beschikbaar in zuiver ASCOM"},
    "env_inside": {"en": "RA driver", "fr": "driver AD", "nl": "RA-driver"},
    "env_flip": {"en": "tracking ends in", "fr": "fin du suivi dans", "nl": "volgen stopt over"},
    "env_updated": {"en": "Read at {t}", "fr": "Lu à {t}", "nl": "Gelezen om {t}"},
    "tt_env": {
        "en": "Read from the mount every 30 s: outside temperature and pressure (those used by the refraction correction, pushed by a weather station or a script), temperature of the right ascension motor driver (:GTMP1#, warmer than the air), time until tracking stops (:Gmte#, the mount's estimate: meridian limit for the current pier side, or horizon limit; with the tube on the \"wrong\" side it can be many hours, up to the lower meridian). The arrow shows the direction of the last change.",
        "fr": "Lu sur la monture toutes les 30 s : température et pression extérieures (celles qu'utilise la correction de réfraction, poussées par une station météo ou un script), température du driver du moteur d'ascension droite (:GTMP1#, plus chaude que l'air), temps avant l'arrêt du suivi (:Gmte#, estimation de la monture : limite méridienne pour le côté du pied actuel, ou limite d'horizon ; tube du « mauvais » côté, cela peut faire de longues heures, jusqu'au méridien inférieur). La flèche indique le sens du dernier changement.",
        "nl": "Elke 30 s van de montering gelezen: buitentemperatuur en luchtdruk (die de refractiecorrectie gebruikt, aangeleverd door een weerstation of een script), temperatuur van de motordriver van de rechte klimming (:GTMP1#, warmer dan de lucht), tijd tot het volgen stopt (:Gmte#, schatting van de montering: meridiaanlimiet voor de huidige pierzijde, of horizonlimiet; met de tubus aan de \"verkeerde\" kant kan dat vele uren zijn, tot de benedenmeridiaan). De pijl toont de richting van de laatste verandering."},
    "tt_dev_not_tracking": {
        "en": "The mount is not tracking (parked, idle or slewing): its right ascension drifts with the sky, so the deviation is not judged against the tolerance.",
        "fr": "La monture ne suit pas (parquée, à l'arrêt ou en pointage) : son ascension droite défile avec le ciel, l'écart n'est donc pas comparé à la tolérance.",
        "nl": "De montering volgt niet (geparkeerd, stil of draaiend): de rechte klimming schuift met de hemel mee, dus de afwijking wordt niet aan de tolerantie getoetst."},
    "st_tracking": {"en": "Tracking", "fr": "En suivi", "nl": "Volgend"},
    "st_parked": {"en": "Parked", "fr": "Parquée", "nl": "Geparkeerd"},
    "st_idle": {"en": "Idle", "fr": "À l'arrêt", "nl": "Stil"},
    "st_slewing": {"en": "Slewing", "fr": "En pointage", "nl": "Zwenkend"},
    "pier_east": {"en": "east", "fr": "est", "nl": "oost"},
    "pier_west": {"en": "west", "fr": "ouest", "nl": "west"},
    "env_temp": {"en": "Air", "fr": "Air", "nl": "Lucht"},
    "lg_pc_mount": {"en": "PC - mount", "fr": "PC - monture", "nl": "Pc - montering"},
    "lg_pc_loop": {"en": "PC loop", "fr": "Boucle PC", "nl": "Pc-lus"},
    "lg_mount_loop": {"en": "Mount loop", "fr": "Boucle monture", "nl": "Monteringslus"},
    "lg_pc_ntp": {"en": "PC - NTP", "fr": "PC - NTP", "nl": "Pc - NTP"},
    "lg_drift": {"en": "Drift", "fr": "Dérive", "nl": "Drift"},
    "lg_loops": {"en": "loops PC/mount", "fr": "boucles PC/monture", "nl": "lussen pc/montering"},
    "lg_mean": {"en": "mean", "fr": "moy.", "nl": "gem."},
    "val_enabled_f": {"en": "enabled", "fr": "activée", "nl": "ingeschakeld"},
    "val_disabled_f": {"en": "disabled", "fr": "désactivée", "nl": "uitgeschakeld"},
    "btn_cancel": {"en": "Cancel", "fr": "Annuler", "nl": "Annuleren"},
    "pref_smooth": {"en": "Rounded curves (never beyond the samples)",
                    "fr": "Courbes arrondies (jamais au-delà des mesures)",
                    "nl": "Afgeronde curven (nooit voorbij de metingen)"},
    "tt_smooth": {
        "en": "AD/DEC curves drawn with a monotone cubic (PCHIP): rounded, yet the highs and lows are exactly the measured samples, never invented. Dots mark the real samples when the span is short. Statistics always use the samples. Unticked: straight segments.",
        "fr": "Courbes AD/DÉC tracées par une cubique monotone (PCHIP) : arrondies, mais les hauts et les bas sont exactement les mesures, jamais inventés. Des points marquent les vraies mesures quand la durée affichée est courte. Les statistiques utilisent toujours les mesures. Décoché : segments droits.",
        "nl": "RK/DEC-curven getekend met een monotone kubische functie (PCHIP): afgerond, maar de toppen en dalen zijn precies de metingen, nooit verzonnen. Punten markeren de echte metingen bij een korte tijdspanne. Statistieken gebruiken altijd de metingen. Uitgevinkt: rechte lijnstukken."},
    "tol_short": {"en": "tol.", "fr": "tol.", "nl": "tol."},
    "chk_speed_follow": {
        "en": "Tracking speed Custom, set by Follow object (r.a. {ra}, dec. {dec})",
        "fr": "Vitesse de suivi Custom, fixée par le suivi d'objet (a.d. {ra}, déc. {dec})",
        "nl": "Volgsnelheid Custom, ingesteld door Object volgen (r.k. {ra}, decl. {dec})"},
    "chk_speed_ko": {"en": "Tracking speed is {a} in the mount preferences, expected {e}",
                     "fr": "La vitesse de suivi est « {a} » dans les préférences de la monture, attendu {e}",
                     "nl": "Volgsnelheid is {a} in de voorkeuren van de montering, verwacht {e}"},
    "menu_manual": {"en": "Manual (PDF)", "fr": "Manuel (PDF)",
                    "nl": "Handleiding (pdf)"},
    "tt_manual": {
        "en": "Open the full manual in your language",
        "fr": "Ouvrir le manuel complet dans votre langue",
        "nl": "De volledige handleiding in uw taal openen"},
    "manual_absent": {
        "en": "The manual was not found next to the application.",
        "fr": "Le manuel est introuvable à côté de l'application.",
        "nl": "De handleiding is niet naast de toepassing gevonden."},

    "tt_zoom_h": {
        "en": "Set horizontal zoom to {zoom}x",
        "fr": "Zoom horizontal {zoom}x",
        "nl": "Horizontale zoom op {zoom}x zetten"},
    "tt_bug_desc": {
        "en": "Describe the issue here...",
        "fr": "Décrivez le problème ici...",
        "nl": "Beschrijf het probleem hier..."},
    "tt_upd_source": {
        "en": "Running from source — update with git.",
        "fr": "Lancé depuis les sources — mettez à jour avec git.",
        "nl": "Vanuit de broncode gestart — werk bij met git."},
    "tt_upd_failed": {
        "en": "The update could not be installed:\n{err}\n\n"
              "Your current version stays in place and works.",
        "fr": "La mise à jour n'a pas pu être installée :\n{err}\n\n"
              "Votre version actuelle reste en place et fonctionne.",
        "nl": "De update kon niet worden geïnstalleerd:\n{err}\n\n"
              "Uw huidige versie blijft staan en werkt."},
    "tt_an_window": {
        "en": "Comprehensive analysis of the recorded session",
        "fr": "Analyse complète de la session enregistrée",
        "nl": "Volledige analyse van de opgenomen sessie"},
    "tt_an_tabs": {
        "en": "The same report, in each language",
        "fr": "Le même rapport, dans chaque langue",
        "nl": "Hetzelfde rapport, in elke taal"},
    "tt_an_export": {
        "en": "Export analysis report as text file",
        "fr": "Exporter le rapport en fichier texte",
        "nl": "Het rapport als tekstbestand exporteren"},
    "tt_an_close": {
        "en": "Close analysis window",
        "fr": "Fermer la fenêtre d'analyse",
        "nl": "Het analysevenster sluiten"},
    # Tooltips. They were hard-coded as "EN: ...\nFR: ..." in the
    # widgets, which showed both languages at once and none in Dutch.
    "tt_connect": {
        "en": "Connect to mount",
        "fr": "Se connecter à la monture",
        "nl": "Verbinding maken met de montering"},
    "tt_disconnect": {
        "en": "Disconnect from mount",
        "fr": "Se déconnecter de la monture",
        "nl": "Verbinding met de montering verbreken"},
    "tt_open_log": {
        "en": "Open and analyze a previous log file",
        "fr": "Ouvrir et analyser un fichier log précédent",
        "nl": "Een eerder logbestand openen en analyseren"},
    "tt_fft_win": {
        "en": "Open FFT analysis window",
        "fr": "Ouvrir la fenêtre d'analyse FFT",
        "nl": "Het FFT-analysevenster openen"},
    "tt_prefs": {
        "en": "Open the settings",
        "fr": "Ouvrir les paramètres",
        "nl": "De instellingen openen"},
    "tt_doc_online": {
        "en": "Open online documentation",
        "fr": "Ouvrir la documentation en ligne",
        "nl": "De online documentatie openen"},
    "tt_bug_github": {
        "en": "Report a bug via GitHub Issues",
        "fr": "Signaler un bug via GitHub Issues",
        "nl": "Een fout melden via GitHub Issues"},
    "tt_check_upd": {
        "en": "Check for new versions on GitHub",
        "fr": "Vérifier les nouvelles versions sur GitHub",
        "nl": "Op GitHub naar nieuwe versies zoeken"},
    "tt_bug_prefilled": {
        "en": "Open GitHub with pre-filled bug report",
        "fr": "Ouvrir GitHub avec le rapport pré-rempli",
        "nl": "GitHub openen met een vooraf ingevuld foutrapport"},
    "tt_bug_cancel": {
        "en": "Cancel bug report",
        "fr": "Annuler le rapport",
        "nl": "Foutmelding annuleren"},
    "tt_upd_install": {
        "en": "Download and install the update",
        "fr": "Télécharger et installer la mise à jour",
        "nl": "De update downloaden en installeren"},
    "tt_upd_skip": {
        "en": "Skip this update",
        "fr": "Ignorer cette mise à jour",
        "nl": "Deze update overslaan"},
    "tt_obs_name": {
        "en": "Observatory name",
        "fr": "Nom de l'observatoire",
        "nl": "Naam van de sterrenwacht"},
    "tt_mount_name": {
        "en": "Mount name",
        "fr": "Nom de la monture",
        "nl": "Naam van de montering"},
    "tt_protocol": {
        "en": "Communication protocol",
        "fr": "Protocole de communication",
        "nl": "Communicatieprotocol"},
    "tt_mount_ip": {
        "en": "Mount IP address",
        "fr": "Adresse IP de la monture",
        "nl": "IP-adres van de montering"},
    "tt_mount_port": {
        "en": "Mount TCP port",
        "fr": "Port TCP de la monture",
        "nl": "TCP-poort van de montering"},
    "tt_serial_port": {
        "en": "Serial port for mount",
        "fr": "Port série de la monture",
        "nl": "Seriële poort van de montering"},
    "tt_serial_baud": {
        "en": "Serial speed — must match the mount's own setting (9600 by default)",
        "fr": "Vitesse de la liaison — elle doit être celle réglée dans la monture (9600 par défaut)",
        "nl": "Snelheid van de verbinding — moet overeenkomen met de instelling in de montering zelf (standaard 9600)"},
    "tt_ascom_id": {
        "en": "ASCOM driver ID",
        "fr": "Identifiant du driver ASCOM",
        "nl": "Identificatie van het ASCOM-stuurprogramma"},
    "tt_ascom_choose": {
        "en": "Open ASCOM Chooser to select mount driver",
        "fr": "Ouvrir le sélecteur ASCOM pour choisir le driver",
        "nl": "De ASCOM-kiezer openen om het stuurprogramma te selecteren"},
    "tt_ratio": {
        "en": "Graph to text box height ratio",
        "fr": "Ratio hauteur graphe/zone texte",
        "nl": "Hoogteverhouding grafiek/tekstvak"},
    "tt_language": {
        "en": "Interface language",
        "fr": "Langue de l'interface",
        "nl": "Taal van de interface"},
    "tt_polling": {
        "en": "Polling frequency",
        "fr": "Fréquence d'interrogation",
        "nl": "Uitleesfrequentie"},
    "tt_run_range": {
        "en": "Running STDEV window length",
        "fr": "Fenêtre de calcul écart-type glissant",
        "nl": "Vensterlengte voor de lopende standaardafwijking"},
    "tt_shift_graphs": {
        "en": "Shift graphs to compensate for running range delay",
        "fr": "Décaler les graphes pour compenser le délai de la plage glissante",
        "nl": "Grafieken verschuiven om de vertraging van het lopende bereik te compenseren"},
    "tt_reference": {
        "en": "Reference for deviations",
        "fr": "Référence pour les déviations",
        "nl": "Referentie voor de afwijkingen"},
    "tt_tol_ra": {
        "en": "RA tolerance in arcseconds",
        "fr": "Tolérance AD en secondes d'arc",
        "nl": "RK-tolerantie in boogseconden"},
    "tt_tol_dec": {
        "en": "DEC tolerance in arcseconds",
        "fr": "Tolérance DÉC en secondes d'arc",
        "nl": "DEC-tolerantie in boogseconden"},
    "tt_tol_ha": {
        "en": "Display RA tolerance in seconds of time (hour angle)",
        "fr": "Afficher la tolérance AD en secondes de temps (angle horaire)",
        "nl": "De RK-tolerantie in tijdseconden tonen (uurhoek)"},
    "tt_tol_sei": {
        "en": "Seismic tolerance as percentage of range",
        "fr": "Tolérance sismique en pourcentage de la plage",
        "nl": "Seismische tolerantie als percentage van het bereik"},
    "tt_log_mode": {
        "en": "What to log",
        "fr": "Quoi journaliser",
        "nl": "Wat er geregistreerd wordt"},
    "tt_site_auto": {
        "en": "Degrees, positive north. Filled from the mount (:Gt#) when it reports one.",
        "fr": "Degrés, positif vers le nord. Rempli depuis la monture (:Gt#) quand elle le donne.",
        "nl": "Graden, positief naar het noorden. Ingevuld vanuit de montering (:Gt#) als die het doorgeeft."},
    "tt_site_lon": {
        "en": "POSITIVE EAST. The LX200 protocol counts the other way; the conversion is done for you when the mount answers.",
        "fr": "POSITIF VERS L'EST. Le protocole LX200 compte à l'envers ; la conversion est faite pour vous quand la monture répond.",
        "nl": "POSITIEF NAAR HET OOSTEN. Het LX200-protocol telt andersom; de omrekening gebeurt voor u zodra de montering antwoordt."},
    "tt_arm": {
        "en": "The log button arms the logger; recording starts at the first TRACKING sample",
        "fr": "Le bouton d'enregistrement arme l'enregistreur ; l'enregistrement démarre au premier échantillon en SUIVI",
        "nl": "De opnameknop zet de logger gereed; de registratie start bij het eerste meetpunt in VOLGEN"},
    "tt_pause": {
        "en": "The session stays open and the file stays the same; samples simply stop. Tracking again resumes in place.",
        "fr": "La session reste ouverte et le fichier reste le même ; les échantillons cessent, c'est tout. Le retour en suivi reprend sur place.",
        "nl": "De sessie blijft open en het bestand blijft hetzelfde; de meetpunten stoppen eenvoudigweg. Zodra er weer gevolgd wordt, hervat de registratie ter plaatse."},
    "tt_pause_delay": {
        "en": "Grace delay -- slews and autofocus finish well inside it",
        "fr": "Délai de grâce — slews et autofocus finissent largement avant",
        "nl": "Respijttijd — zwenkbewegingen en autofocus zijn er ruim binnen klaar"},
    "tt_sunrise": {
        "en": "Unticked: recording starts whenever the mount tracks, day or night, and the session ends when you stop it. Ticked: needs a known site. Only daylight ends a night: a mount that parks at 02:00 and resumes at 03:00 stays one night, one file, one report.",
        "fr": "Décoché : l'enregistrement démarre dès que la monture suit, de jour comme de nuit, et la session dure jusqu'à ce que vous l'arrêtiez. Coché : demande un site connu. Seul le jour termine une nuit : une monture qui parque à 02 h et repart à 03 h reste une seule nuit, un seul fichier, un seul rapport.",
        "nl": "Uitgevinkt: de registratie start zodra de montering volgt, dag of nacht, en de sessie loopt tot u haar stopt. Aangevinkt: vereist een bekende locatie. Alleen het daglicht beëindigt een nacht: een montering die om 02:00 parkeert en om 03:00 verdergaat, blijft één nacht, één bestand, één rapport."},
    "tt_delay_slew": {
        "en": "Nothing is recorded while the mount slews; recording resumes this many seconds after the slew ENDS (the mount settings are checked at that moment)",
        "fr": "Rien n'est enregistré pendant la rotation ; l'enregistrement reprend ce nombre de secondes après la FIN de la rotation (les réglages de la monture sont vérifiés à ce moment)",
        "nl": "Tijdens het zwenken wordt niets geregistreerd; de registratie hervat dit aantal seconden na het EINDE van de zwenking (de instellingen van de montering worden dan gecontroleerd)"},
    "tt_axial": {
        "en": "Axial position monitoring mode",
        "fr": "Mode de surveillance position axiale",
        "nl": "Bewakingsmodus voor de aspositie"},
    "tt_axial_ascom": {
        "en": "Not available in pure ASCOM: the axis angles are 10Micron commands. Choose LX200, or tick \"10Micron commands through the ASCOM driver\".",
        "fr": "Indisponible en ASCOM pur : les angles des axes sont des commandes 10Micron. Choisir LX200, ou cocher « Commandes 10Micron via le pilote ASCOM ».",
        "nl": "Niet beschikbaar in zuiver ASCOM: de ashoeken zijn 10Micron-commando's. Kies LX200, of vink \"10Micron-commando's via de ASCOM-driver\" aan."},
    "tt_reset_mode": {
        "en": "When to automatically reset buffers",
        "fr": "Quand réinitialiser automatiquement les tampons",
        "nl": "Wanneer de buffers automatisch worden gewist"},
    "tt_dump_mode": {
        "en": "When to save the graphs as images on their own. Every automatic choice saves them each time the graph has filled with new data (a continuous record of the night); parking, or each slew and parking, add an image at those moments, with the target's vertical scale.",
        "fr": "Quand enregistrer les graphes en images d'office. Tout choix automatique les enregistre chaque fois que le graphe s'est rempli de nouvelles données (un relevé continu de la nuit) ; le parcage, ou chaque pointage et le parcage, ajoutent une image à ces moments-là, à l'échelle verticale de la cible.",
        "nl": "Wanneer de grafieken vanzelf als afbeelding worden opgeslagen. Elke automatische keuze slaat ze op telkens als de grafiek met nieuwe gegevens gevuld is (een doorlopend verslag van de nacht); parkeren, of elke zwenking en parkeren, voegen op die momenten een afbeelding toe, met de verticale schaal van het object."},
    "tt_close_mode": {
        "en": "When to automatically close log files",
        "fr": "Quand fermer automatiquement les fichiers log",
        "nl": "Wanneer de logbestanden automatisch worden gesloten"},
    "tt_history": {
        "en": "Number of lines in the history text area",
        "fr": "Nombre de lignes dans la zone d'historique",
        "nl": "Aantal regels in het geschiedenisvak"},
    "tt_ntp_on": {
        "en": "Enable NTP time comparison",
        "fr": "Activer la comparaison temps NTP",
        "nl": "De tijdvergelijking met NTP inschakelen"},
    "tt_ntp_server": {
        "en": "NTP server address",
        "fr": "Adresse du serveur NTP",
        "nl": "Adres van de NTP-server"},
    "tt_ntp_interval": {
        "en": "NTP polling interval",
        "fr": "Intervalle d'interrogation NTP",
        "nl": "Uitleesinterval voor NTP"},
    "tt_sei_on": {
        "en": "Enable seismometer data display",
        "fr": "Activer l'affichage sismomètre",
        "nl": "De weergave van de seismometer inschakelen"},
    "tt_sei_port": {
        "en": "Serial port for seismometer",
        "fr": "Port série du sismomètre",
        "nl": "Seriële poort van de seismometer"},
    "tt_sei_freq": {
        "en": "Seismometer sampling frequency",
        "fr": "Fréquence d'échantillonnage sismomètre",
        "nl": "Bemonsteringsfrequentie van de seismometer"},
    "tt_sei_offset": {
        "en": "Added to every reading to centre the data on zero (as in MountMonitor 3): a sensor resting around -300 needs 300.",
        "fr": "Ajouté à chaque mesure pour centrer les données sur zéro (comme MountMonitor 3) : un capteur au repos vers -300 demande 300.",
        "nl": "Opgeteld bij elke meting om de gegevens rond nul te centreren (zoals MountMonitor 3): een sensor die rond -300 rust, vraagt 300."},
    "tt_sei_range": {
        "en": "Vertical range for seismic graph",
        "fr": "Plage verticale du graphe sismique",
        "nl": "Verticaal bereik van de seismische grafiek"},
    "tt_chk_refr": {
        "en": "Verify refraction correction at startup and after each slew",
        "fr": "Vérifier la correction de réfraction au démarrage et après chaque rotation",
        "nl": "De refractiecorrectie controleren bij het starten en na elke zwenkbeweging"},
    "tt_chk_refr_mode": {
        "en": "Expected refraction correction mode",
        "fr": "Mode attendu de la correction de réfraction",
        "nl": "Verwachte modus van de refractiecorrectie"},
    "tt_chk_rate": {
        "en": "Verify tracking rate matches expected value",
        "fr": "Vérifier que la vitesse de suivi correspond à la valeur attendue",
        "nl": "Controleren of de volgsnelheid overeenkomt met de verwachte waarde"},
    "tt_chk_rate_val": {
        "en": "Expected tracking rate",
        "fr": "Vitesse de suivi attendue",
        "nl": "Verwachte volgsnelheid"},
    "tt_chk_gps": {
        "en": "Verify GPS clock synchronization",
        "fr": "Vérifier la synchronisation GPS",
        "nl": "De gps-kloksynchronisatie controleren"},
    "tt_chk_gps_val": {
        "en": "Expected GPS sync state",
        "fr": "État attendu de la synchro GPS",
        "nl": "Verwachte staat van de gps-synchronisatie"},
    "tt_chk_dual": {
        "en": "Verify dual tracking status",
        "fr": "Vérifier l'état du suivi deux axes (:Gdat#)",
        "nl": "De status van dual tracking controleren"},
    "tt_chk_dual_val": {
        "en": "Expected dual tracking state",
        "fr": "État attendu du suivi deux axes",
        "nl": "Verwachte staat van dual tracking"},
    "tt_ra": {
        "en": "Right Ascension",
        "fr": "Ascension Droite",
        "nl": "Rechte klimming"},
    "tt_dec": {
        "en": "Declination",
        "fr": "Déclinaison",
        "nl": "Declinatie"},
    "tt_freq": {
        "en": "Polling frequency and sample count",
        "fr": "Fréquence d'acquisition et nombre d'échantillons",
        "nl": "Uitleesfrequentie en aantal meetpunten"},
    "consent_question": {
        "en": "Allow MountMonitor to report its own problems?",
        "fr": "Autoriser MountMonitor à signaler ses problèmes ?",
        "nl": "MountMonitor toestaan zijn eigen problemen te melden?"},
    "consent_detail": {
        "en": "If the application crashes, freezes or fails to start, it can "
              "report it by itself to whoever maintains it. You will have "
              "nothing to do, and nothing else is ever sent: not your tracking "
              "data, not your file names, not your user name.",
        "fr": "Si l'application plante, se fige ou refuse de démarrer, elle peut "
              "l'annoncer toute seule à celui qui la maintient. Vous n'aurez rien "
              "à faire, et rien d'autre n'est envoyé : ni vos données de suivi, "
              "ni vos noms de fichiers, ni votre nom d'utilisateur.",
        "nl": "Als de toepassing vastloopt, blokkeert of niet wil starten, kan "
              "zij dat zelf melden aan wie haar onderhoudt. U hoeft niets te "
              "doen, en er wordt niets anders verstuurd: niet uw volggegevens, "
              "niet uw bestandsnamen, niet uw gebruikersnaam."},
    "consent_oui": {"en": "Allow", "fr": "Autoriser", "nl": "Toestaan"},
    "crash_titre": {"en": "Crash report", "fr": "Rapport de plantage",
                    "nl": "Crashrapport"},
    "crash_texte": {
        "en": "MountMonitor crashed during the last session.",
        "fr": "MountMonitor a planté lors de la dernière session.",
        "nl": "MountMonitor is tijdens de vorige sessie vastgelopen."},
    "crash_erreur": {"en": "Error", "fr": "Erreur", "nl": "Fout"},
    "crash_question": {
        "en": "Would you like to report this crash on GitHub?",
        "fr": "Voulez-vous signaler ce plantage sur GitHub ?",
        "nl": "Wilt u deze crash melden op GitHub?"},
    "crash_anonyme": {
        "en": "(all paths are anonymized)",
        "fr": "(tous les chemins sont anonymisés)",
        "nl": "(alle paden worden geanonimiseerd)"},
    "crash_signaler": {"en": "Report on GitHub", "fr": "Signaler sur GitHub",
                       "nl": "Melden op GitHub"},
    "crash_ignorer": {"en": "Dismiss", "fr": "Ignorer", "nl": "Negeren"},
    "consent_non": {"en": "No thanks", "fr": "Non merci", "nl": "Nee, bedankt"},
    "nuit_coucher": {"en": "Sunset", "fr": "Coucher", "nl": "Zonsondergang"},
    "nuit_nautique": {"en": "Naut. twilight", "fr": "Crép. nautique",
                      "nl": "Nautische schemering"},
    "nuit_lever": {"en": "Sunrise", "fr": "Lever", "nl": "Zonsopkomst"},
    "nuit_noire": {"en": "Astronomical night", "fr": "Nuit noire",
                   "nl": "Astronomische nacht"},
    "nuit_pas_de_nuit_noire": {
        "en": "No astronomical night tonight: the Sun stays above -18 deg.",
        "fr": "Pas de nuit noire cette nuit : le Soleil reste au-dessus de -18°.",
        "nl": "Geen astronomische nacht vannacht: de zon blijft boven -18 graden."},
    "nuit_jour_permanent": {
        "en": "The Sun does not set at this site today.",
        "fr": "Le Soleil ne se couche pas sur ce site aujourd'hui.",
        "nl": "De zon gaat vandaag niet onder op deze locatie."},
    "pref_site": {"en": "Observing site", "fr": "Site d'observation",
                  "nl": "Waarnemingslocatie"},
    "pref_site_lat": {"en": "Latitude (deg, + north)", "fr": "Latitude (°, + nord)",
                      "nl": "Breedtegraad (°, + noord)"},
    "pref_site_lon": {"en": "Longitude (deg, + EAST)", "fr": "Longitude (°, + EST)",
                      "nl": "Lengtegraad (°, + OOST)"},
    "pref_site_elev": {"en": "Elevation (m)", "fr": "Altitude (m)", "nl": "Hoogte (m)"},
    "pref_site_group": {"en": "Observing site", "fr": "Site d'observation",
                        "nl": "Waarnemingslocatie"},
    "pref_site_intro": {
        "en": "Read from the mount (:Gt#, :Gg#, :Gev#) at each connection and kept here, so that a night replayed later still has its twilights. Type it only if your mount or driver does not report its site.",
        "fr": "Lu sur la monture (:Gt#, :Gg#, :Gev#) à chaque connexion et conservé ici, pour qu'une nuit relue plus tard ait encore ses crépuscules. À saisir seulement si la monture ou son pilote ne donne pas son site.",
        "nl": "Bij elke verbinding van de montering gelezen (:Gt#, :Gg#, :Gev#) en hier bewaard, zodat een later afgespeelde nacht nog zijn schemeringen heeft. Alleen invullen als de montering of de driver de locatie niet doorgeeft."},
    "pref_site_from_mount": {
        "en": "Reported by the connected mount (:Gt#, :Gg#, :Gev#); change it on the mount.",
        "fr": "Donné par la monture connectée (:Gt#, :Gg#, :Gev#) ; c'est sur la monture qu'il se change.",
        "nl": "Doorgegeven door de verbonden montering (:Gt#, :Gg#, :Gev#); wijzig het op de montering."},
    "t_nuit": {"en": "NIGHT EPHEMERIS", "fr": "ÉPHÉMÉRIDES DE LA NUIT",
               "nl": "EFEMERIDEN VAN DE NACHT"},
    "nuit_site": {"en": "Site", "fr": "Site", "nl": "Locatie"},
    "nuit_duree_noire": {"en": "Astronomical night lasts", "fr": "Durée de nuit noire",
                         "nl": "Duur astronomische nacht"},
    "nuit_couverture": {"en": "Session covers", "fr": "La session couvre",
                        "nl": "De sessie bedekt"},
    "nuit_avant": {"en": "recorded before nightfall",
                   "fr": "enregistré avant la nuit noire",
                   "nl": "opgenomen voor het donker"},
    "nuit_apres": {"en": "recorded after dawn", "fr": "enregistré après l'aube",
                   "nl": "opgenomen na het ochtendgloren"},
    "nuit_pas_de_site": {
        "en": "No site known: set it in Settings to get the twilights.",
        "fr": "Site inconnu : renseignez-le dans les paramètres pour avoir les crépuscules.",
        "nl": "Locatie onbekend: stel deze in bij Instellingen voor de schemeringen."},
    "btn_armed_log": {"en": "Armed: starts when the mount tracks",
                      "fr": "Armé : démarre quand la monture suit",
                      "nl": "Gereed: start zodra de montering volgt"},
    "btn_armed_night": {"en": "Armed: starts at nightfall",
                        "fr": "Armé : démarre à la nuit",
                        "nl": "Gereed: start bij het invallen van de nacht"},
    "tt_armed": {
        "en": "Nothing is being recorded yet. The log opens by itself once the mount tracks (and, in \"Night only\" mode, the Sun is down). Click to disarm; right click for the automatic options.",
        "fr": "Rien n'est encore enregistré. Le journal s'ouvrira seul quand la monture suivra (et, en mode « La nuit seulement », que le Soleil sera couché). Cliquer pour désarmer ; clic droit pour les options automatiques.",
        "nl": "Er wordt nog niets opgenomen. Het log opent vanzelf zodra de montering volgt (en, in de modus \"Alleen 's nachts\", de zon onder is). Klik om uit te schakelen; rechtsklik voor de automatische opties."},
    "logging_armed_day": {
        "en": "The mount tracks, but the Sun is up: recording will start at nightfall. To record by day too, untick \"Night only\" (right click on the log button, or Settings).",
        "fr": "La monture suit, mais il fait jour : l'enregistrement démarrera à la nuit. Pour enregistrer aussi de jour, décocher « La nuit seulement » (clic droit sur le bouton d'enregistrement, ou Paramètres).",
        "nl": "De montering volgt, maar de zon is op: de registratie start bij het invallen van de nacht. Om ook overdag op te nemen: \"Alleen 's nachts\" uitvinken (rechtsklik op de logknop, of Instellingen)."},
    "logging_armed": {
        "en": "Logger armed: recording starts when the mount begins tracking.",
        "fr": "Enregistreur armé : l'enregistrement démarrera quand la monture suivra.",
        "nl": "Logger gereed: de registratie start zodra de montering volgt."},
    "logging_disarmed": {"en": "Logger disarmed.", "fr": "Enregistreur désarmé.",
                         "nl": "Logger uitgeschakeld."},
    "logging_autostart": {
        "en": "Mount is tracking: recording started.",
        "fr": "La monture suit : enregistrement démarré.",
        "nl": "De montering volgt: registratie gestart."},
    "logging_autostop": {
        "en": "Sun is up: night over, recording stopped and report written.",
        "fr": "Le Soleil est levé : nuit terminée, enregistrement arrêté et rapport écrit.",
        "nl": "De zon is op: nacht voorbij, registratie gestopt en rapport geschreven."},
    "logging_suspendu": {
        "en": "Mount no longer tracking: recording suspended, same night kept.",
        "fr": "La monture ne suit plus : enregistrement suspendu, la nuit reste ouverte.",
        "nl": "De montering volgt niet meer: registratie onderbroken, de nacht blijft open."},
    "logging_repris": {
        "en": "Tracking again: recording resumed in the same file.",
        "fr": "Suivi retrouvé : enregistrement repris dans le même fichier.",
        "nl": "Weer aan het volgen: registratie hervat in hetzelfde bestand."},
    "pref_pause": {
        "en": "Suspend recording when the mount stops tracking",
        "fr": "Suspendre l'enregistrement quand la monture cesse de suivre",
        "nl": "Registratie onderbreken zodra de montering stopt met volgen"},
    "pref_close_sunrise": {
        "en": "Night only: record after sunset, end the night and write the report at sunrise",
        "fr": "La nuit seulement : enregistrer après le coucher du Soleil, clore la nuit et écrire le rapport à son lever",
        "nl": "Alleen 's nachts: opnemen na zonsondergang, de nacht afsluiten en het rapport schrijven bij zonsopkomst"},
    "pref_unattended": {"en": "Unattended operation", "fr": "Fonctionnement sans surveillance",
                        "nl": "Onbemande werking"},
    "pref_unattended_intro": {
        "en": "For an observatory PC that starts everything at boot: launch MountMonitor with --connect (or tick the first box). Untick \"Night only\" to record day-time sessions too (solar observing).",
        "fr": "Pour un PC d'observatoire qui lance tout au démarrage : lancer MountMonitor avec --connect (ou cocher la première case). Décocher « La nuit seulement » pour enregistrer aussi de jour (observation solaire).",
        "nl": "Voor een observatorium-pc die alles bij het opstarten start: MountMonitor starten met --connect (of het eerste vakje aanvinken). Vink \"Alleen 's nachts\" uit om ook overdag op te nemen (zonnewaarnemingen)."},
    "pref_connect_launch": {
        "en": "Connect to the mount when MountMonitor opens",
        "fr": "Se connecter à la monture à l'ouverture de MountMonitor",
        "nl": "Met de montering verbinden zodra MountMonitor opent"},
    "tt_connect_launch": {
        "en": "For an observatory PC that starts on its own: connects at launch and, while the mount does not answer, tries again every 30 s. Same as starting MountMonitor with --connect.",
        "fr": "Pour un PC d'observatoire qui démarre seul : connexion au lancement et, tant que la monture ne répond pas, nouvel essai toutes les 30 s. Équivaut à lancer MountMonitor avec --connect.",
        "nl": "Voor een observatorium-pc die vanzelf opstart: verbindt bij het openen en probeert het, zolang de montering niet antwoordt, elke 30 s opnieuw. Hetzelfde als MountMonitor starten met --connect."},
    "pref_autostart": {
        "en": "Start recording when the mount starts tracking",
        "fr": "Démarrer l'enregistrement quand la monture se met à suivre",
        "nl": "Registratie starten zodra de montering begint te volgen"},
    "lang_auto": {"en": "Automatic (system)", "fr": "Automatique (système)",
                  "nl": "Automatisch (systeem)"},
    "lang_restart_titre": {"en": "Language changed", "fr": "Langue changée",
                           "nl": "Taal gewijzigd"},
    "lang_restart_texte": {
        "en": "The interface language will be applied when MountMonitor restarts.",
        "fr": "La langue de l'interface sera appliquée au prochain démarrage de MountMonitor.",
        "nl": "De taal van de interface wordt toegepast bij de volgende start van MountMonitor."},
    "lang_restart_now": {"en": "Restart now", "fr": "Redémarrer maintenant",
                         "nl": "Nu herstarten"},
    "lang_restart_later": {"en": "Later", "fr": "Plus tard", "nl": "Later"},
    "lang_restart_bloque": {
        "en": "Logging is running: the restart is not offered so the night is not cut short.",
        "fr": "L'enregistrement est en cours : le redémarrage n'est pas proposé, pour ne pas couper la nuit.",
        "nl": "De registratie loopt: herstarten wordt niet aangeboden om de nacht niet af te breken."},
    "menu_preferences": {"en": "Settings", "fr": "Paramètres", "nl": "Instellingen"},
    "menu_quit": {"en": "Quit", "fr": "Quitter", "nl": "Afsluiten"},
    "menu_about": {"en": "About", "fr": "À propos", "nl": "Over"},
    "menu_help_contents": {"en": "Help Contents", "fr": "Contenu de l'aide", "nl": "Helponderwerpen"},
    "menu_online_help": {"en": "Online Help", "fr": "Aide en ligne", "nl": "Online help"},
    "menu_report_bug": {"en": "Report a Bug on GitHub", "fr": "Signaler un bug sur GitHub",
                        "nl": "Een fout melden op GitHub"},
    "proto_lx200_serie": {"en": "LX200 (Serial)", "fr": "LX200 (série)", "nl": "LX200 (serieel)"},
    "proto_simulation": {"en": "Simulation", "fr": "Simulation", "nl": "Simulatie"},
    "bauds": {"en": "Baud rate", "fr": "Débit (bauds)", "nl": "Baudrate"},
    "val_sidereal": {"en": "sidereal", "fr": "sidéral", "nl": "siderisch"},
    "val_lunar": {"en": "lunar", "fr": "lunaire", "nl": "maan"},
    "val_solar": {"en": "solar", "fr": "solaire", "nl": "zon"},
    "val_king": {"en": "King", "fr": "King", "nl": "King"},
    "val_sync": {"en": "synchronising", "fr": "synchronisé", "nl": "synchroniserend"},
    "val_nosync": {"en": "not synchronising", "fr": "non synchronisé", "nl": "niet synchroniserend"},
    "val_enabled": {"en": "enabled", "fr": "activé", "nl": "ingeschakeld"},
    "val_disabled": {"en": "disabled", "fr": "désactivé", "nl": "uitgeschakeld"},
    "erreur_prefixe": {"en": "Error: ", "fr": "Erreur : ", "nl": "Fout: "},
    "ascom_windows_seul": {"en": "ASCOM exists only on Windows.",
                           "fr": "ASCOM n'existe que sous Windows.",
                           "nl": "ASCOM bestaat alleen onder Windows."},
    "deja_ouvert": {
        "en": "MountMonitor is already running.\n\nLook in the taskbar: the window is "
              "probably behind another one.",
        "fr": "MountMonitor est déjà ouvert.\n\nRegardez dans la barre des tâches : la "
              "fenêtre est sans doute derrière une autre.",
        "nl": "MountMonitor is al geopend.\n\nKijk in de taakbalk: het venster staat "
              "waarschijnlijk achter een ander venster."},
    "write_error": {"en": "Log files can no longer be written (disk full?)",
                    "fr": "Les fichiers de session ne s'écrivent plus (disque plein ?)",
                    "nl": "De logbestanden worden niet meer geschreven (schijf vol?)"},
    "mount_alert_title": {"en": "Mount alert", "fr": "Alerte monture", "nl": "Waarschuwing montering"},
    "mount_alert_text": {"en": "Mount settings check:", "fr": "Vérification de la monture :",
                         "nl": "Controle van de montering:"},
    "about_texte": {
        "en": "<h2>MountMonitor {v}</h2><p>Real-time telescope mount monitoring.</p>"
              "<p>Successor of the original Java MountMonitor v3.40<br>by Nicolàs de Hilster "
              "(2018-2021), developed jointly with him.</p><p>Python/PyQt6/pyqtgraph — © ARP273-ROSE, MIT License</p>",
        "fr": "<h2>MountMonitor {v}</h2><p>Surveillance de monture télescope en temps réel.</p>"
              "<p>Successeur du MountMonitor v3.40 original (Java)<br>de Nicolàs de "
              "Hilster (2018-2021), développé avec lui.</p><p>Python/PyQt6/pyqtgraph — © ARP273-ROSE, licence MIT</p>",
        "nl": "<h2>MountMonitor {v}</h2><p>Realtime bewaking van een telescoopmontering.</p>"
              "<p>Opvolger van het oorspronkelijke Java-programma MountMonitor v3.40<br>"
              "van Nicolàs de Hilster (2018-2021), samen met hem ontwikkeld.</p><p>Python/PyQt6/pyqtgraph — © ARP273-ROSE, "
              "MIT-licentie</p>"},
    "menu_create_shortcut": {"en": "Create Desktop Shortcut", "fr": "Créer un raccourci sur le bureau", "nl": "Snelkoppeling maken"},

    # Connection
    "connecting": {"en": "Connecting...", "fr": "Connexion...", "nl": "Verbinden..."},
    "connected": {"en": "Connected", "fr": "Connecté", "nl": "Verbonden"},
    "disconnected": {"en": "Disconnected", "fr": "Déconnecté", "nl": "Niet verbonden"},
    "connection_failed": {"en": "Connection failed", "fr": "Échec de connexion", "nl": "Verbinding mislukt"},
    "auto_connect_retry": {
        "en": "Automatic connection: the mount does not answer (attempt {n}), new attempt in {s} s",
        "fr": "Connexion automatique : la monture ne répond pas (essai {n}), nouvel essai dans {s} s",
        "nl": "Automatisch verbinden: de montering antwoordt niet (poging {n}), nieuwe poging over {s} s"},
    "connection_restored": {"en": "Connection restored", "fr": "Connexion restaurée", "nl": "Verbinding hersteld"},
    "reconnecting": {"en": "Reconnecting...", "fr": "Reconnexion...", "nl": "Opnieuw verbinden..."},

    # Mount status
    "mount_tracking": {"en": "The mount is tracking", "fr": "La monture est en suivi", "nl": "De montering volgt"},
    "mount_slewing": {"en": "The mount is slewing", "fr": "La monture pivote", "nl": "De montering zwenkt"},
    "mount_parked": {"en": "The mount is parked", "fr": "La monture est parquée", "nl": "De montering is geparkeerd"},
    "mount_idle": {"en": "The mount is idle", "fr": "La monture est au repos", "nl": "De montering is inactief"},

    # Graphs
    "right_ascension": {"en": "RIGHT ASCENSION", "fr": "ASCENSION DROITE", "nl": "RECHTE KLIMMING"},
    "declination": {"en": "DECLINATION", "fr": "DÉCLINAISON", "nl": "DECLINATIE"},
    "seismic": {"en": "SEISMIC", "fr": "SISMIQUE", "nl": "SEISMISCH"},
    "time_graph": {"en": "TIME", "fr": "TEMPS", "nl": "TIJD"},
    "ra_short": {"en": "RA", "fr": "AD", "nl": "RK"},
    "dec_short": {"en": "DEC", "fr": "DÉC", "nl": "DEC"},

    # Statistics
    "stdev": {"en": "STDEV", "fr": "ÉCART-TYPE", "nl": "STDEV"},
    "min_value": {"en": "Min", "fr": "Min", "nl": "Min"},
    "max_value": {"en": "Max", "fr": "Max", "nl": "Max"},
    "range_value": {"en": "Range", "fr": "Plage", "nl": "Bereik"},
    "tolerance": {"en": "Tolerance", "fr": "Tolérance", "nl": "Tolerantie"},
    "tolerance_exceeded": {"en": "Tolerance exceeded!", "fr": "Tolérance dépassée !", "nl": "Tolerantie overschreden!"},
    "tolerance_ok": {"en": "Within tolerance", "fr": "Dans la tolérance", "nl": "Binnen de tolerantie"},

    # FFT
    "fft_title": {"en": "FFT Analysis", "fr": "Analyse FFT", "nl": "FFT-analyse"},
    "fft_span": {"en": "Analysed:", "fr": "Durée analysée :", "nl": "Geanalyseerd:"},
    "fft_span_all": {"en": "Whole buffer", "fr": "Tout le tampon", "nl": "Hele buffer"},
    "tt_fft_span": {
        "en": "The spectra are computed on the last minutes chosen here, the same stretch of time for RA, DEC and the seismometer, so that their lines can be compared. \"Whole buffer\": everything held in memory (50,000 samples: about 7 h of mount data at 2 Hz, 41 min of seismometer at 20 Hz). Also applies to the spectra written in the log.",
        "fr": "Les spectres portent sur les dernières minutes choisies ici, la même durée pour AD, DEC et le sismomètre, pour pouvoir comparer leurs raies. « Tout le tampon » : tout ce qui est en mémoire (50 000 points : environ 7 h de monture à 2 Hz, 41 min de sismomètre à 20 Hz). S'applique aussi aux spectres écrits dans le log.",
        "nl": "De spectra worden berekend over de hier gekozen laatste minuten, dezelfde tijdspanne voor RA, DEC en de seismometer, zodat hun lijnen te vergelijken zijn. \"Hele buffer\": alles in het geheugen (50.000 punten: ongeveer 7 uur montering bij 2 Hz, 41 min seismometer bij 20 Hz). Geldt ook voor de spectra in de log."},
    "frequency_domain": {"en": "Frequency Domain", "fr": "Domaine fréquentiel", "nl": "Frequentiedomein"},
    "period_domain": {"en": "Period Domain", "fr": "Domaine temporel", "nl": "Periodedomein"},

    # Preferences
    "pref_general": {"en": "General", "fr": "Général", "nl": "Algemeen"},
    "pref_processing": {"en": "Processing", "fr": "Traitement", "nl": "Verwerking"},
    "pref_auxiliary": {"en": "Auxiliary", "fr": "Auxiliaire", "nl": "Hulpapparatuur"},
    "pref_misc": {"en": "Miscellaneous", "fr": "Divers", "nl": "Overig"},
    "pref_observatory": {"en": "Observatory name", "fr": "Nom de l'observatoire", "nl": "Naam sterrenwacht"},
    "pref_mount_name": {"en": "Mount name", "fr": "Nom de la monture", "nl": "Naam montering"},
    "pref_mount_ip": {"en": "Mount IP address", "fr": "Adresse IP de la monture", "nl": "IP-adres montering"},
    "pref_mount_port": {"en": "Mount port", "fr": "Port de la monture", "nl": "Poort montering"},
    "pref_protocol": {"en": "Protocol", "fr": "Protocole", "nl": "Protocol"},
    "pref_polling": {"en": "Polling frequency (Hz)", "fr": "Fréquence d'interrogation (Hz)", "nl": "Uitleesfrequentie (Hz)"},
    "pref_running_range": {"en": "Running range (s)", "fr": "Plage glissante (s)", "nl": "Lopend bereik (s)"},
    "pref_reference": {"en": "Reference", "fr": "Référence", "nl": "Referentie"},
    "pref_tolerance_ra": {"en": "RA tolerance (arcsec)", "fr": "Tolérance AD (arcsec)", "nl": "RK-tolerantie (boogseconden)"},
    "pref_tolerance_ra_s": {"en": "RA tolerance (seconds of time)", "fr": "Tolérance AD (secondes de temps)",
                            "nl": "RK-tolerantie (tijdseconden)"},
    "pref_tolerance_dec": {"en": "DEC tolerance (arcsec)", "fr": "Tolérance DÉC (arcsec)", "nl": "DEC-tolerantie (boogseconden)"},
    "pref_log_mode": {"en": "Logging", "fr": "Journalisation", "nl": "Loggen"},
    "pref_ntp_enabled": {"en": "Use NTP server", "fr": "Utiliser un serveur NTP", "nl": "NTP-server gebruiken"},
    "pref_ntp_server": {"en": "NTP server address", "fr": "Adresse du serveur NTP", "nl": "Adres NTP-server"},
    "pref_seismometer": {"en": "Seismometer", "fr": "Sismomètre", "nl": "Seismometer"},
    "pref_mount_checks": {"en": "Mount checks", "fr": "Vérifications monture", "nl": "Controles montering"},
    "pref_connection": {"en": "Connection", "fr": "Connexion", "nl": "Verbinding"},
    "pref_layout": {"en": "Layout", "fr": "Mise en page", "nl": "Indeling"},
    "pref_graph_ratio": {"en": "Graph:Textbox ratio", "fr": "Ratio graphe:texte", "nl": "Verhouding grafiek:tekst"},
    "pref_polling_group": {"en": "Polling", "fr": "Acquisition", "nl": "Uitlezen"},
    "pref_correct_graphs": {"en": "Align graphs on the running window", "fr": "Recaler les graphes sur la fenêtre glissante", "nl": "Grafieken uitlijnen op het lopende venster"},
    "pref_log_mode_label": {"en": "Mode", "fr": "Mode", "nl": "Modus"},
    "pref_delay_slew": {"en": "Delay after slew (s)", "fr": "Délai après pointage (s)", "nl": "Wachttijd na zwenken (s)"},
    "pref_axial_mode": {"en": "Axial mode", "fr": "Mode axial", "nl": "Axiale modus"},
    "pref_ntp_group": {"en": "NTP Time Server", "fr": "Serveur NTP", "nl": "NTP-tijdserver"},
    "pref_ntp_interval": {"en": "Interval (s)", "fr": "Intervalle (s)", "nl": "Interval (s)"},
    "pref_sei_offset": {"en": "Offset", "fr": "Décalage", "nl": "Offset"},
    "pref_show_ra_ha": {"en": "Show RA as HA [s]", "fr": "AD en HA [s]", "nl": "RK tonen als UH [s]"},
    "pref_ascom_driver": {"en": "ASCOM Driver", "fr": "Pilote ASCOM", "nl": "ASCOM-driver"},
    "pref_reset_mode": {"en": "Reset mode", "fr": "Mode réinitialisation", "nl": "Resetmodus"},
    "pref_dump_graphs": {"en": "Dump graphs", "fr": "Export graphes", "nl": "Grafieken exporteren"},
    "pref_close_files": {"en": "Close files", "fr": "Fermer fichiers", "nl": "Bestanden sluiten"},
    "pref_tolerance_seismic": {"en": "Seismic tolerance (%)", "fr": "Tolérance sismique (%)", "nl": "Seismische tolerantie (%)"},
    "pref_history_lines": {"en": "History lines", "fr": "Lignes d'historique", "nl": "Regels historie"},
    "pref_expected_value": {"en": "Expected value", "fr": "Valeur attendue", "nl": "Verwachte waarde"},
    "pref_serial_port": {"en": "Serial port", "fr": "Port série", "nl": "Seriële poort"},
    "pref_select_ascom": {"en": "Select...", "fr": "Sélectionner...", "nl": "Selecteren..."},
    "pref_language": {"en": "Language", "fr": "Langue", "nl": "Taal"},
    "pref_enable": {"en": "Enable", "fr": "Activer", "nl": "Inschakelen"},
    "pref_frequency": {"en": "Frequency (Hz)", "fr": "Fréquence (Hz)", "nl": "Frequentie (Hz)"},
    "pref_range": {"en": "Range", "fr": "Plage", "nl": "Bereik"},

    # Logging
    "logging_started": {"en": "Logging started", "fr": "Journalisation démarrée", "nl": "Loggen gestart"},
    "logging_stopped": {"en": "Logging stopped", "fr": "Journalisation arrêtée", "nl": "Loggen gestopt"},
    "new_log_files": {"en": "New log files created", "fr": "Nouveaux fichiers log créés", "nl": "Nieuwe logbestanden aangemaakt"},

    # Log replay & analysis
    "menu_open_log": {"en": "Open Log...", "fr": "Ouvrir un log...", "nl": "Log openen..."},
    "open_log_title": {"en": "Open Log File", "fr": "Ouvrir un fichier log", "nl": "Logbestand openen"},
    "replay_loaded": {
        "en": "Log loaded: {samples} samples, duration {duration}",
        "fr": "Log chargé : {samples} échantillons, durée {duration}",
    "nl": "Log geladen: {samples} meetpunten, duur {duration}",
},
    "replay_no_data": {
        "en": "No data found in this log file",
        "fr": "Aucune donnée trouvée dans ce fichier log",
    "nl": "Geen gegevens gevonden in dit logbestand",
},
    "replay_mode": {"en": "REPLAY MODE", "fr": "MODE RELECTURE", "nl": "HERHAALMODUS"},
    "report_saved": {
        "en": "Night report saved",
        "fr": "Rapport de nuit enregistré",
    "nl": "Nachtrapport opgeslagen",
},
    "replay_graphs_failed": {
        "en": "Graphs could not be drawn (the report opens anyway)",
        "fr": "Les graphes n'ont pas pu être tracés (le rapport s'ouvre quand même)",
    "nl": "Grafieken konden niet worden getekend (het rapport opent toch)",
},
    "replay_fft_failed": {
        "en": "FFT could not be computed (the report opens anyway)",
        "fr": "La FFT n'a pas pu être calculée (le rapport s'ouvre quand même)",
    "nl": "FFT kon niet worden berekend (het rapport opent toch)",
},
    "replay_report_failed": {
        "en": "The night report could not be built",
        "fr": "Le rapport de nuit n'a pas pu être construit",
    "nl": "Het nachtrapport kon niet worden opgebouwd",
},
    "analysis_complete": {
        "en": "Analysis complete",
        "fr": "Analyse terminée",
    "nl": "Analyse voltooid",
},

    # Zoom
    "horizontal_zoom": {"en": "Horizontal Zoom", "fr": "Zoom horizontal", "nl": "Horizontale zoom"},
    "time_span": {"en": "Time span", "fr": "Durée affichée", "nl": "Getoonde tijdspanne"},
    "vertical_zoom": {"en": "Vertical scale", "fr": "Échelle verticale", "nl": "Verticale schaal"},
    "zoom_data": {"en": "Data only (median centred)", "fr": "Données seules (centré médiane)", "nl": "Alleen gegevens (gecentreerd op mediaan)"},
    "zoom_tolerance": {"en": "Tolerance", "fr": "Tolérance", "nl": "Tolerantie"},
    "zoom_maximum": {"en": "Maximum (data/tolerance)", "fr": "Maximum (données/tolérance)", "nl": "Maximum (gegevens/tolerantie)"},
    "zoom_minmax": {"en": "Min/Max value lines", "fr": "Lignes Min/Max", "nl": "Min/Max-lijnen"},

    # Reset
    "reset_minmax": {"en": "Reset Min/Max", "fr": "Réinitialiser Min/Max", "nl": "Min/Max resetten"},
    "reset_buffers": {"en": "Reset Buffers", "fr": "Réinitialiser les tampons", "nl": "Buffers resetten"},
    "reset_both": {"en": "Reset Buffers and Min/Max", "fr": "Réinitialiser tampons et Min/Max", "nl": "Buffers en Min/Max resetten"},
    "reset_new_files": {"en": "New Files", "fr": "Nouveaux fichiers", "nl": "Nieuwe bestanden"},

    # Simulation
    "sim_mount": {"en": "Mount simulation active", "fr": "Simulation monture active", "nl": "Simulatie montering actief"},
    "sim_seismometer": {"en": "Seismometer simulation active", "fr": "Simulation sismomètre active", "nl": "Simulatie seismometer actief"},
    "sim_all": {"en": "Full simulation mode", "fr": "Mode simulation complète", "nl": "Volledige simulatiemodus"},

    # Auto-update
    "update_available": {"en": "Update Available", "fr": "Mise à jour disponible", "nl": "Update beschikbaar"},
    "update_current": {"en": "Current version", "fr": "Version actuelle", "nl": "Huidige versie"},
    "update_new": {"en": "New version", "fr": "Nouvelle version", "nl": "Nieuwe versie"},
    "update_download": {"en": "Download && Install", "fr": "Télécharger && installer", "nl": "Downloaden && installeren"},
    "update_skip": {"en": "Skip", "fr": "Ignorer", "nl": "Overslaan"},
    "update_checking": {"en": "Checking for updates...", "fr": "Vérification des mises à jour...", "nl": "Controleren op updates..."},
    "update_up_to_date": {
        "en": "You are running the latest version ({version}).",
        "fr": "Vous utilisez la dernière version ({version}).",
    "nl": "U gebruikt de nieuwste versie ({version}).",
},
    "update_unverified": {
        "en": "Could not check for a version newer than {version}.\n\nCheck your connection, or open the download page.",
        "fr": "Impossible de vérifier s'il existe une version plus récente que la {version}.\n\nVérifiez votre connexion, ou ouvrez la page de téléchargement.",
        "nl": "Kan niet controleren of er een nieuwere versie dan {version} is.\n\nControleer uw verbinding of open de downloadpagina.",
    },
    "update_open_page": {"en": "Open the download page", "fr": "Ouvrir la page de téléchargement", "nl": "Downloadpagina openen"},
    "update_changelog": {"en": "Changelog", "fr": "Notes de version", "nl": "Wijzigingen"},
    "update_failed": {
        "en": "Update failed. Please try again or download manually.",
        "fr": "La mise à jour a échoué. Réessayez ou téléchargez manuellement.",
    "nl": "Update mislukt. Probeer opnieuw of download handmatig.",
},
    "update_success": {
        "en": "Update installed successfully. MountMonitor will restart.",
        "fr": "Mise à jour installée. MountMonitor va redémarrer.",
    "nl": "Update geïnstalleerd. MountMonitor wordt opnieuw gestart.",
},
    "update_downloading": {"en": "Downloading update...", "fr": "Téléchargement en cours...", "nl": "Update downloaden..."},
    "update_applying": {"en": "Applying update...", "fr": "Application de la mise à jour...", "nl": "Update toepassen..."},
    "update_error": {
        "en": "Could not check for updates.\nPlease check your internet connection.",
        "fr": "Impossible de vérifier les mises à jour.\nVérifiez votre connexion internet.",
    "nl": "Kan niet controleren op updates.\nControleer uw internetverbinding.",
},
    "menu_check_updates": {"en": "Check for Updates...", "fr": "Vérifier les mises à jour...", "nl": "Controleren op updates..."},

    # Bug report (enhanced)
    "bug_report_title": {"en": "Report a Bug", "fr": "Signaler un bug", "nl": "Een fout melden"},
    "bug_report_send": {"en": "Open on GitHub", "fr": "Ouvrir sur GitHub", "nl": "Openen op GitHub"},
    "bug_report_cancel": {"en": "Cancel", "fr": "Annuler", "nl": "Annuleren"},
    "bug_report_description": {
        "en": "Describe the problem:",
        "fr": "Décrivez le problème :",
    "nl": "Beschrijf het probleem:",
},
    "bug_report_info": {
        "en": "System information will be included automatically (anonymized).",
        "fr": "Les informations système seront incluses automatiquement (anonymisées).",
    "nl": "Systeeminformatie wordt automatisch meegestuurd",
},

    # Crash report dialog (improved)
    "crash_title": {
        "en": "Crash Report",
        "fr": "Rapport de crash",
    "nl": "Crashrapport",
},
    "crash_detected": {
        "en": "MountMonitor crashed during the last session.",
        "fr": "MountMonitor a planté lors de la dernière session.",
    "nl": "MountMonitor is tijdens de vorige sessie vastgelopen.",
},
    "crash_send": {"en": "Report on GitHub", "fr": "Signaler sur GitHub", "nl": "Melden op GitHub"},
    "crash_dismiss": {"en": "Dismiss", "fr": "Ignorer", "nl": "Negeren"},

    # Status panel labels
    "label_ra": {"en": "RA:", "fr": "AD :", "nl": "RK:"},
    "label_dec": {"en": "DEC:", "fr": "DÉC :", "nl": "DEC:"},
    "samples": {"en": "samples", "fr": "échantillons", "nl": "meetpunten"},
    "error_status": {"en": "Error", "fr": "Erreur", "nl": "Fout"},

    # Buttons
    "btn_connect": {"en": "Connect", "fr": "Connecter", "nl": "Verbinden"},
    "btn_disconnect": {"en": "Disconnect", "fr": "Déconnecter", "nl": "Verbinding verbreken"},
    "btn_start_log": {"en": "Start Log", "fr": "Démarrer log", "nl": "Log starten"},
    "btn_stop_log": {"en": "Stop Log", "fr": "Arrêter log", "nl": "Log stoppen"},

    # Messages
    "graphs_exported": {"en": "Graphs exported", "fr": "Graphes exportés", "nl": "Grafieken geëxporteerd"},
    "loading_file": {"en": "Loading", "fr": "Chargement", "nl": "Laden"},
    "no_serial_port": {
        "en": "No serial port configured",
        "fr": "Aucun port série configuré",
    "nl": "Geen seriële poort ingesteld",
},
    "no_ascom_driver": {
        "en": "No ASCOM driver selected",
        "fr": "Aucun driver ASCOM sélectionné",
    "nl": "Geen ASCOM-driver geselecteerd",
},
    "protocol_not_impl": {
        "en": "Protocol not yet implemented",
        "fr": "Protocole non implémenté",
    "nl": "Protocol nog niet geïmplementeerd",
},
    "parked_auto_analysis": {
        "en": "Mount parked — automatic night analysis...",
        "fr": "Monture parquée — analyse automatique de la nuit...",
    "nl": "Montering geparkeerd — automatische nachtanalyse...",
},
    "dump_graphs_action": {"en": "Dump Graphs", "fr": "Exporter graphes", "nl": "Grafieken exporteren"},

    # Graph labels
    "deviation": {"en": "Deviation", "fr": "Déviation", "nl": "Afwijking"},
    "time_label": {"en": "Time", "fr": "Temps", "nl": "Tijd"},
    "time_graph_title": {
        "en": "TIME — PC vs Mount Clock",
        "fr": "TEMPS — PC vs Horloge monture",
    "nl": "TIJD — Pc vs. klok montering",
},
    "time_diff": {"en": "Time diff", "fr": "Diff. temps", "nl": "Tijdverschil"},
    "seismic_title": {
        "en": "SEISMIC — Vibrations",
        "fr": "SISMIQUE — Vibrations",
    "nl": "SEISMISCH — Trillingen",
},
    "amplitude": {"en": "Amplitude", "fr": "Amplitude", "nl": "Amplitude"},
    "seismic_counts": {"en": "Amplitude (ADC counts)", "fr": "Amplitude (coups ADC)",
                       "nl": "Amplitude (ADC-tellingen)"},
    "amplitude_peak": {"en": "Amplitude (\u2033 peak)",
                       "fr": "Amplitude (\u2033 crête)",
                       "nl": "Amplitude (\u2033 piek)"},
    "axial_title": {
        "en": "AXIAL — Speed / Displacement",
        "fr": "AXIAL — Vitesse / Déplacement",
    "nl": "AXIAAL — Snelheid / Verplaatsing",
},
    "axial_disp_label": {"en": "Displacement", "fr": "Déplacement",
                         "nl": "Verplaatsing"},
    "sei_perdu": {"en": "Seismometer lost on {port} ({e}): retrying in the background",
                  "fr": "Sismomètre perdu sur {port} ({e}) : nouvel essai en arrière-plan",
                  "nl": "Seismometer kwijt op {port} ({e}): nieuwe poging op de achtergrond"},
    "log_start_failed": {"en": "Log files could not be created, nothing is recorded",
                         "fr": "Impossible de créer les fichiers de log, rien n'est enregistré",
                         "nl": "Logbestanden konden niet worden aangemaakt, er wordt niets opgeslagen"},
    "axial_velocity_title": {"en": "AXIAL VELOCITY", "fr": "VITESSE AXIALE",
                             "nl": "AXIALE SNELHEID"},
    "axial_displacement_title": {"en": "AXIAL DISPLACEMENT", "fr": "DÉPLACEMENT AXIAL",
                                 "nl": "AXIALE VERPLAATSING"},
    "axial_dev_label": {"en": "Speed - reference", "fr": "Vitesse - référence",
                        "nl": "Snelheid - referentie"},
    "speed_label": {"en": "Speed", "fr": "Vitesse", "nl": "Snelheid"},
    "frequency_label": {"en": "Frequency", "fr": "Fréquence", "nl": "Frequentie"},
    "period_label": {"en": "Period", "fr": "Période", "nl": "Periode"},

    # Preferences combobox items
    "ref_target_missing": {
        "en": "Reference \"Mount target coordinates\": the mount gives no target (none set, or the driver does not expose it); the median is used until it does",
        "fr": "Référence « Coordonnées cible monture » : la monture ne donne pas de cible (aucune définie, ou le pilote ne l'expose pas) ; la médiane sert en attendant",
        "nl": "Referentie \"Doelcoördinaten montering\": de montering geeft geen doel (niet ingesteld, of de driver geeft het niet door); tot dan wordt de mediaan gebruikt"},
    "ref_target_set": {
        "en": "Reference: mount target RA {ra}  DEC {dec}",
        "fr": "Référence : cible de la monture AD {ra}  DÉC {dec}",
        "nl": "Referentie: doel van de montering RK {ra}  DEC {dec}"},
    "ref_median": {"en": "Median", "fr": "Médiane", "nl": "Mediaan"},
    "ref_target": {
        "en": "Mount target coordinates",
        "fr": "Coordonnées cible monture",
    "nl": "Doelcoördinaten montering",
},
    "log_all": {"en": "All", "fr": "Tout", "nl": "Alles"},
    "log_tracking_only": {
        "en": "Only when tracking",
        "fr": "Suivi uniquement",
    "nl": "Alleen tijdens volgen",
},
    "axial_off": {"en": "Off", "fr": "Désactivé", "nl": "Uit"},
    "axial_velocity": {"en": "Axial velocity", "fr": "Vitesse axiale", "nl": "Axiale snelheid"},
    "axial_displacement": {
        "en": "Axial displacement",
        "fr": "Déplacement axial",
    "nl": "Axiale verplaatsing",
},
    "mode_manual": {"en": "Manual", "fr": "Manuel", "nl": "Handmatig"},
    "mode_slewing": {"en": "When slewing", "fr": "En pointage", "nl": "Bij het zwenken"},
    "mode_parking": {"en": "When parking", "fr": "Au parcage", "nl": "Bij het parkeren"},
    "dump_full": {"en": "When the graph fills", "fr": "Quand le graphe est plein", "nl": "Wanneer de grafiek vol is"},
    "dump_full_park": {"en": "When the graph fills + at parking", "fr": "Graphe plein + au parcage",
                       "nl": "Grafiek vol + bij het parkeren"},
    "dump_full_slew": {"en": "When the graph fills + at each slew and parking",
                       "fr": "Graphe plein + à chaque pointage et au parcage",
                       "nl": "Grafiek vol + bij elke zwenking en het parkeren"},

    # Mount checks labels
    "check_refr_status_label": {
        "en": "Check if refraction setting is",
        "fr": "Vérifier que la réfraction est",
        "nl": "Controleren of de refractie-instelling is"},
    "tt_chk_refr_status": {
        "en": "Whether the mount applies refraction correction at all (:GREF#).",
        "fr": "Si la monture applique ou non la correction de réfraction (:GREF#).",
        "nl": "Of de montering de refractiecorrectie toepast (:GREF#)."},
    "chk_refr_status_ok": {"en": "Refraction correction: {v}", "fr": "Correction de réfraction : {v}",
                           "nl": "Refractiecorrectie: {v}"},
    "chk_refr_status_ko": {"en": "Refraction correction is '{a}', expected '{e}'",
                           "fr": "La correction de réfraction est « {a} », attendu « {e} »",
                           "nl": "Refractiecorrectie is '{a}', verwacht '{e}'"},
    "check_refraction_label": {
        "en": "Check if refraction update is",
        "fr": "Vérifier que la mise à jour de la réfraction est",
    "nl": "Refractiecorrectie controleren",
},
    "check_tracking_label": {
        "en": "Check if tracking rate is",
        "fr": "Vérifier vitesse de suivi",
    "nl": "Volgsnelheid controleren",
},
    "check_gps_label": {
        "en": "Check if GPS clock sync is",
        "fr": "Vérifier synchro GPS",
    "nl": "GPS-synchronisatie controleren",
},
    "check_dual_label": {
        "en": "Check if dual tracking is",
        "fr": "Vérifier que le suivi deux axes est",
    "nl": "Dubbele tracking controleren",
},
    "refraction_not_updating": {
        "en": "Not updating",
        "fr": "Pas de mise à jour",
    "nl": "Wordt niet bijgewerkt",
},
    "refraction_not_tracking": {
        "en": "Not updating while tracking",
        "fr": "Pas de maj en suivi",
    "nl": "Wordt niet bijgewerkt tijdens volgen",
},
    "refraction_continuous": {
        "en": "Continuously updating",
        "fr": "Mise à jour continue",
    "nl": "Wordt continu bijgewerkt",
},

    # Tooltips
    "tt_connect": {
        "en": "Connect to the telescope mount",
        "fr": "Se connecter à la monture du télescope",
    "nl": "Verbinding maken met de montering",
},
    "tt_disconnect": {
        "en": "Disconnect from the mount",
        "fr": "Se déconnecter de la monture",
    "nl": "Verbinding met de montering verbreken",
},
    "tt_start_logging": {
        "en": "Start recording data to log files",
        "fr": "Démarrer l'enregistrement des données",
    "nl": "Beginnen met het opnemen van gegevens",
},
    "tt_stop_logging": {
        "en": "Stop recording data",
        "fr": "Arrêter l'enregistrement",
    "nl": "Stoppen met opnemen",
},
    "tt_fft": {
        "en": "Open FFT analysis window",
        "fr": "Ouvrir la fenêtre d'analyse FFT",
    "nl": "Het FFT-analysevenster openen",
},
}


# Supported languages, in the order they appear in Settings.
# Dutch is there because MountMonitor started as a Dutch program: the original
# v3.40 is by Nicolàs de Hilster (Starmountain Survey & Consultancy BV).
LANGUAGES = {
    'en': "English",
    'fr': "Français",
    'nl': "Nederlands",
}
DEFAULT_LANGUAGE = 'en'


def detect_language() -> str:
    """System language, restricted to what we actually translate.

    ``locale.getdefaultlocale`` is deprecated since Python 3.11 and removed in
    3.13, and on Windows it returns the *format* locale rather than the display
    language. We therefore try, in order: the usual environment variables (which
    Linux and macOS honour), then the Windows display language, then the format
    locale as a last resort.
    """
    codes = []
    try:
        import os
        for var in ('LANGUAGE', 'LC_ALL', 'LC_MESSAGES', 'LANG'):
            val = os.environ.get(var)
            if val:
                codes.extend(val.replace(':', ',').split(','))
    except Exception:
        pass
    try:  # Windows display language, which is what the user actually reads
        import ctypes
        name = ctypes.windll.kernel32.GetUserDefaultUILanguage()  # type: ignore[attr-defined]
        codes.append(locale.windows_locale.get(name, ''))
    except Exception:
        pass
    try:
        codes.append(locale.setlocale(locale.LC_CTYPE) or '')
    except Exception:
        pass
    try:  # removed in Python 3.13, kept for older interpreters
        codes.append((locale.getdefaultlocale() or ('',))[0] or '')
    except Exception:
        pass

    for code in codes:
        code = (code or '').strip().lower().replace('-', '_')
        if not code or code in ('c', 'posix'):
            continue
        root = code.split('_')[0].split('.')[0]
        if root in LANGUAGES:
            return root
    return DEFAULT_LANGUAGE


def set_language(lang: str):
    """Set the current language: a code from LANGUES, or 'auto'."""
    global _current_lang
    if lang == 'auto':
        _current_lang = detect_language()
    elif lang in LANGUAGES:
        _current_lang = lang
    else:
        # An unknown code must not leave the interface half-translated.
        _current_lang = DEFAULT_LANGUAGE
    _install_qt_translation(_current_lang)


_qt_translator = None


def _install_qt_translation(lang: str) -> None:
    """Qt's own texts (standard buttons: "Cancel", "Yes"...) in the same
    language. Without it a French window showed OK / Cancel."""
    global _qt_translator
    try:
        from PyQt6.QtCore import QTranslator, QLibraryInfo
        from PyQt6.QtWidgets import QApplication
        app = QApplication.instance()
        if app is None:
            return
        if _qt_translator is not None:
            app.removeTranslator(_qt_translator)
            _qt_translator = None
        if lang == "en":
            return
        translator = QTranslator()
        folder = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
        if translator.load(f"qtbase_{lang}", folder):
            app.installTranslator(translator)
            _qt_translator = translator
    except Exception:
        pass


def get_language() -> str:
    """Get the current language code."""
    return _current_lang


def T(key: str, lang: str | None = None) -> str:
    """Translate a key, falling back to English then to the key itself.

    A missing translation shows the English text, never an empty label: an
    untranslated string is a cosmetic flaw, a blank button is a broken program.
    """
    l = lang or _current_lang
    entry = TX.get(key)
    if entry is None:
        return key
    value = entry.get(l)
    if value:
        return value
    return entry.get(DEFAULT_LANGUAGE) or key


def available_languages() -> dict:
    """Code -> native name, for the Preferences dialog."""
    return dict(LANGUAGES)


# Auto-detect on import
set_language('auto')
