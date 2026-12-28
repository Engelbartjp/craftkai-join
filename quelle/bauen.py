#!/usr/bin/env python3
"""Baut join.craftkai.com nach docs/ (DE und EN).
  python3 quelle/bauen.py --ziel https://script.google.com/macros/s/.../exec   Live-Fassung
  python3 quelle/bauen.py --vorschau ORDNER                                    Vorschau, sendet nichts"""
import argparse, json, pathlib, re, shutil, html
W = pathlib.Path(__file__).resolve().parent.parent
a = argparse.ArgumentParser(); a.add_argument("--ziel"); a.add_argument("--vorschau"); a = a.parse_args()
if not a.ziel and not a.vorschau: raise SystemExit("--ziel oder --vorschau angeben, sonst würde das Formular nichts senden")
AUS = pathlib.Path(a.vorschau) if a.vorschau else W / "docs"
IX = "index.html" if a.vorschau else ""
if a.vorschau: shutil.copytree(W / "docs", AUS, dirs_exist_ok=True, ignore=shutil.ignore_patterns("*.html", "CNAME", "*.txt", "*.xml"))

WAS = ["ausstellen", "verkaufen", "workshop"]; WANN = ["mai", "oktober", "november", "studio"]
T = {
"de": dict(
  titel="Mitmachen bei den Craftkai-Events 2027", beschr="Craftkai sucht Leute, die mit den Händen arbeiten, für die Events im Mai, Oktober und November 2027 in Berlin und Hamburg. Stell Dich kurz vor.",
  sprung="Direkt zur Vorstellung", club="Gemeinschaft der Handwerker", sprwahl="Sprache", menue="Craftkai", start="Zur Startseite von Craftkai",
  nav=[("Start","/"),("Artikel","/articles"),("Workshops","/workshops"),("Produkte","/products"),("Dienste","/services")],
  leisteB="Events 2027", leiste="Handwerk aus Japan und Europa in Berlin & Hamburg", hajime="So beginnt man in Japan, wenn man sich vorstellt: hajimemashite.",
  h1="Wir suchen Leute, die mit den Händen arbeiten.",
  wort=["2027 machen wir wieder Events, auf denen Handwerk und Kunst aus Japan und Europa gezeigt, verkauft und ausprobiert werden. Beim ersten, im Oktober 2026 in Berlin, waren 26 Aussteller dabei und rund 3.500 Leute kamen vorbei. Sieben Handwerker reisten dafür aus Japan an.",
        "Das <span lang=\"ja\">会</span> in Craftkai liest man kai, es steht für Zusammenkommen. Wir möchten eine gute Mischung zusammenbringen, damit sich der Tag für alle lohnt: für Dich, für Deine Nachbarn am Stand nebenan und für die Besucher. Eine Mappe oder eine eigene Website brauchst Du nicht. Erzähl uns einfach, wer Du bist und was Du machst."],
  orte=[("Mai","Berlin, Schwerpunkt Holz"),("Oktober und November","Berlin und Hamburg")],
  satz="""<p class="gruss">Hallo Craftkai,</p>
<p>ich heiße {vorname} {nachname}<br> und mache {handwerk}.</p>
{was}
{wann}
<p>Ihr erreicht mich unter {email} oder {telefon}.</p>
<p>Mehr von mir gibt es hier: {web}</p>""",
  cap=dict(vorname="Vorname", nachname="Nachname, bitte kein Künstlername", handwerk="Dein Handwerk oder Deine Kunst (freiwillig)", email="E-Mail", telefon="Telefon", web="Website oder Instagram (freiwillig)"),
  wasL="Ich wäre gerne dabei und möchte", was=dict(ausstellen="ausstellen", verkaufen="verkaufen", workshop="einen Workshop geben"),
  wannL="Am liebsten", wann=dict(mai="im Mai", oktober="im Oktober", november="im November", studio="zwischendurch in Eurem Studio in Berlin"),
  senden="Vorstellung abschicken",
  unver="Das ist unverbindlich und kostet nichts. Die Konditionen für die Events besprechen wir vorher mit Dir.",
  b2b="Diese Seite richtet sich an Betriebe, Selbstständige und freiberuflich Tätige, auch im Nebenerwerb (§ 14 BGB).",
  ds="Craftkai nutzt Deine Angaben nur, um Dich zu Deiner Anfrage per E-Mail oder Telefon zu kontaktieren und die Events zu planen (Art. 6 Abs. 1 lit. b und f DSGVO). Der Nutzung kannst Du jederzeit widersprechen: support@craftkai.com. Alles Weitere steht in den",
  dsl="Datenschutzhinweisen für Geschäftskontakte",
  rest=[("Was danach passiert",["Wir lesen jede Vorstellung selbst und melden uns per E-Mail oder Telefon. Dann reden wir darüber, was Du mitbringst, welches Event passt und was Du dafür brauchst.","Die genauen Tage und Orte sagen wir Dir, sobald sie feststehen."]),
        ("Unser Studio in Berlin",["Zwischen den Events kannst Du unser Studio nutzen, zum Beispiel für einen eigenen Workshop. Hast Du etwas, das wir zusammen vermarkten können, dann schreib es dazu."])],
  imp="Impressum", priv="Datenschutz",
  nojs="Zum Abschicken braucht Dein Browser JavaScript. Du kannst uns auch direkt schreiben:",
  js=dict(betreff="Workshop Producer Interessent", offen="noch offen", was=dict(ausstellen="Ausstellen", verkaufen="Verkaufen", workshop="Workshop geben"), wann=dict(mai="Event Mai 2027", oktober="Event Oktober 2027", november="Event November 2027", studio="Studio Berlin (ganzjährig)"),
    fehlt="Da fehlt noch etwas, die Stellen sind rot markiert.", fehler=dict(vorname="Bitte Vornamen eintragen", nachname="Bitte Nachnamen eintragen", email="Bitte E-Mail-Adresse prüfen", telefon="Bitte Nummer prüfen", was="Bitte mindestens eins ankreuzen"),
    sendet="Wird gesendet", dankeH="Danke, {n}!", dankeT="Deine Vorstellung ist bei uns angekommen. Wir lesen sie und melden uns per E-Mail oder Telefon bei Dir.", nochmal="Noch jemanden vorstellen",
    vorschauH="Vorschau: Es wurde nichts gesendet", vorschauT="So sieht die Mail aus, die später ankommt:", panneH="Das Senden hat nicht geklappt", panneT="Versuche es bitte noch einmal, oder schick uns den Text direkt an", kopieren="Text kopieren", kopiert="Kopiert")),
"en": dict(
  titel="Take part in the Craftkai events 2027", beschr="Craftkai is looking for people who work with their hands for its events in Berlin and Hamburg in May, October and November 2027. Introduce yourself in a few lines.",
  sprung="Skip to the introduction", club="Community of makers", sprwahl="Language", menue="Craftkai", start="Go to the Craftkai homepage",
  nav=[("Home","/"),("Articles","/articles"),("Workshops","/workshops"),("Products","/products"),("Services","/services")],
  leisteB="Events 2027", leiste="Craft from Japan and Europe in Berlin & Hamburg", hajime="How you begin in Japan when you introduce yourself: hajimemashite.",
  h1="We are looking for people who work with their hands.",
  wort=["In 2027 we are holding more events where craft and art from Japan and Europe are shown, sold and tried out. At the first one, in Berlin in October 2026, there were 26 exhibitors and around 3,500 people came by. Seven makers travelled from Japan for it.",
        "The <span lang=\"ja\">会</span> in Craftkai is read kai and stands for coming together. We want to bring together a good mix, so that the day is worthwhile for everyone: for you, for your neighbours at the next stand and for the visitors. You do not need a portfolio or your own website. Just tell us who you are and what you make."],
  orte=[("May","Berlin, with a focus on wood"),("October and November","Berlin and Hamburg")],
  satz="""<p class="gruss">Hello Craftkai,</p>
<p>my name is {vorname} {nachname}<br> and I make {handwerk}.</p>
{was}
{wann}
<p>You can reach me at {email} or {telefon}.</p>
<p>There is more of my work here: {web}</p>""",
  cap=dict(vorname="First name", nachname="Last name, not an artist name please", handwerk="Your craft or art (optional)", email="Email", telefon="Phone", web="Website or Instagram (optional)"),
  wasL="I would like to take part and", was=dict(ausstellen="exhibit", verkaufen="sell", workshop="run a workshop"),
  wannL="Preferably", wann=dict(mai="in May", oktober="in October", november="in November", studio="in between, at your studio in Berlin"),
  senden="Send introduction",
  unver="This is free and not binding. We will go through the terms for the events with you beforehand.",
  b2b="This page is for businesses, the self-employed and freelancers, including those working part-time (section 14 of the German Civil Code).",
  ds="Craftkai uses your details only to contact you about your enquiry by email or phone and to plan the events (Art. 6(1)(b) and (f) GDPR). You can object at any time: support@craftkai.com. Everything else is in our",
  dsl="privacy notice for business contacts",
  rest=[("What happens next",["We read every introduction ourselves and get in touch by email or phone. Then we talk about what you would bring, which event suits you and what you need for it.","We will tell you the exact dates and venues as soon as they are fixed."]),
        ("Our studio in Berlin",["Between events you can use our studio, for example for a workshop of your own. If you have something we could market together, mention it in your introduction."])],
  imp="Legal notice", priv="Privacy",
  nojs="Sending needs JavaScript. You can also write to us directly:",
  js=dict(betreff="Workshop Producer Interessent", offen="noch offen", was=dict(ausstellen="Ausstellen", verkaufen="Verkaufen", workshop="Workshop geben"), wann=dict(mai="Event Mai 2027", oktober="Event Oktober 2027", november="Event November 2027", studio="Studio Berlin (ganzjährig)"),
    fehlt="Something is missing, we have marked it in red.", fehler=dict(vorname="Please add your first name", nachname="Please add your last name", email="Please check your email", telefon="Please check the number", was="Please tick at least one"),
    sendet="Sending", dankeH="Thank you, {n}!", dankeT="Your introduction has reached us. We will read it and get in touch by email or phone.", nochmal="Introduce someone else",
    vorschauH="Preview: nothing was sent", vorschauT="This is the email that will arrive later:", panneH="Sending did not work", panneT="Please try again, or send us the text directly at", kopieren="Copy text", kopiert="Copied")),
}
RECHT = {
"de": ("Datenschutzhinweise für Geschäftskontakte", "Stand: 28. Dezember 2026", """
<p>Diese Hinweise gelten für join.craftkai.com. Die Seite richtet sich an Betriebe, Selbstständige und freiberuflich Tätige (Unternehmer nach § 14 BGB). Auch im geschäftlichen Kontakt sind Dein Name, Deine E-Mail-Adresse und Deine Telefonnummer personenbezogene Daten. Deshalb informieren wir Dich hier nach Art. 13 DSGVO.</p>
<h2>1. Wer verantwortlich ist</h2>
<p>Tomoko Engelbart-Igami, IgamiLab<br>Chausseestraße 41b, 10115 Berlin, Deutschland<br>E-Mail: support@craftkai.com<br>Telefon: 030 3435-9582</p>
<p>Ein Datenschutzbeauftragter ist nicht benannt, weil wir dazu nicht verpflichtet sind.</p>
<h2>2. Dein Formular</h2>
<p>Wir verarbeiten, was Du einträgst: Vorname, Nachname, E-Mail-Adresse, Telefonnummer und was Du bei uns machen möchtest. Wenn Du es angibst, auch die gewünschten Events, Dein Handwerk oder Deine Kunst und Deine Website oder Dein Instagram-Profil. Dazu kommen die gewählte Sprache und zum Schutz vor Spam die Zeit, die das Ausfüllen gedauert hat.</p>
<p>Wir nutzen die Angaben, um</p>
<ul><li>Deine Anfrage zu prüfen und Dich dazu per E-Mail oder Telefon zu kontaktieren,</li><li>die Teilnehmer der Events auszuwählen und die Events zu planen,</li><li>über die Nutzung unseres Studios zu sprechen, wenn Du das angekreuzt hast.</li></ul>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, soweit Du selbst Vertragspartner werden möchtest. Sonst, etwa wenn Du für einen Betrieb schreibst, ist es Art. 6 Abs. 1 lit. f DSGVO. Unser berechtigtes Interesse ist es, Geschäftskontakte aufzubauen und die Events sorgfältig zusammenzustellen.</p>
<p>Einen Newsletter bekommst Du durch das Formular nicht. Wir verkaufen Deine Daten nicht und geben sie nicht für Werbung weiter.</p>
<h2>3. Pflichtangaben</h2>
<p>Du bist nicht verpflichtet, uns Daten zu geben. Ohne Name, E-Mail-Adresse, Telefonnummer und die Angabe, was Du machen möchtest, können wir Deine Anfrage aber nicht bearbeiten. Alle anderen Felder sind freiwillig.</p>
<h2>4. Wer die Daten erhält</h2>
<ul>
<li><b>Google Ireland Limited, Dublin:</b> Das Formular wird über Google Apps Script in unserem Google-Workspace-Konto als E-Mail an uns gesendet. Google verarbeitet die Angaben in unserem Auftrag (Art. 28 DSGVO). Beim Absenden erhält Google technisch bedingt auch Deine IP-Adresse.</li>
<li><b>INWX GmbH &amp; Co. KG, Berlin:</b> Dort liegt unser Postfach support@craftkai.com. Auch INWX verarbeitet die Daten in unserem Auftrag.</li>
<li><b>GitHub, Inc., San Francisco, USA:</b> GitHub liefert diese Seite aus (GitHub Pages) und speichert dabei aus Sicherheitsgründen die IP-Adresse der Besucher. Rechtsgrundlage ist unser berechtigtes Interesse an einem sicheren und zuverlässigen Betrieb (Art. 6 Abs. 1 lit. f DSGVO). Deine Formularangaben gehen nicht an GitHub.</li>
</ul>
<p>Innerhalb von Craftkai sehen nur die Personen Deine Angaben, die Events und Studio betreuen.</p>
<h2>5. Übermittlung in die USA</h2>
<p>Bei Google und GitHub können Daten in den USA verarbeitet werden. Ist der Empfänger nach dem EU-US Data Privacy Framework zertifiziert, gilt der Angemessenheitsbeschluss der Europäischen Kommission (Art. 45 DSGVO). Im Übrigen gelten Standardvertragsklauseln (Art. 46 DSGVO).</p>
<h2>6. Wie lange wir speichern</h2>
<p>Kommt es zu keiner Zusammenarbeit, löschen wir Deine Angaben spätestens zwölf Monate nach dem letzten Kontakt. Kommt ein Vertrag zustande, gelten die gesetzlichen Aufbewahrungsfristen, insbesondere nach § 147 AO und § 257 HGB.</p>
<h2>7. Cookies und Schriften</h2>
<p>Diese Seite setzt keine Cookies und misst keine Besuche. Die Schriften liegen auf der Seite selbst und werden nicht von Google geladen.</p>
<h2>8. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18) und Datenübertragbarkeit (Art. 20).</p>
<p><b>Widerspruchsrecht (Art. 21 DSGVO): Soweit wir Deine Daten auf Grundlage berechtigter Interessen verarbeiten, kannst Du dem aus Gründen, die sich aus Deiner besonderen Situation ergeben, jederzeit widersprechen. Der Nutzung für Direktwerbung kannst Du jederzeit ohne Angabe von Gründen widersprechen.</b></p>
<p>Eine kurze Nachricht an support@craftkai.com genügt. Du kannst Dich außerdem bei einer Aufsichtsbehörde beschweren. Für uns zuständig ist die Berliner Beauftragte für Datenschutz und Informationsfreiheit, Alt-Moabit 59-61, 10555 Berlin, <a href="https://www.datenschutz-berlin.de">www.datenschutz-berlin.de</a>.</p>
<p>Eine automatisierte Entscheidung im Sinne von Art. 22 DSGVO findet nicht statt. Über die Teilnahme an den Events entscheiden Menschen.</p>
<p>Für die Website craftkai.com gilt deren eigene <a href="https://craftkai.com/datenschutz">Datenschutzerklärung</a>.</p>"""),
"en": ("Privacy notice for business contacts", "As of 28 December 2026. If the two versions differ, the German version applies.", """
<p>This notice applies to join.craftkai.com. The page is for businesses, the self-employed and freelancers (entrepreneurs under section 14 of the German Civil Code). Your name, email address and phone number are personal data in a business context too, so we are informing you here under Art. 13 GDPR.</p>
<h2>1. Who is responsible</h2>
<p>Tomoko Engelbart-Igami, IgamiLab<br>Chausseestraße 41b, 10115 Berlin, Germany<br>Email: support@craftkai.com<br>Phone: +49 30 3435-9582</p>
<p>We have not appointed a data protection officer because we are not required to.</p>
<h2>2. Your form</h2>
<p>We process what you enter: first name, last name, email address, phone number and what you would like to do with us. If you provide it, we also process the events you chose, your craft or art, and your website or Instagram profile. We also receive the language you selected and, to protect against spam, the time it took to fill in the form.</p>
<p>We use these details to</p>
<ul><li>review your enquiry and contact you about it by email or phone,</li><li>select participants for the events and plan the events,</li><li>talk to you about using our studio, if you ticked that option.</li></ul>
<p>The legal basis is Art. 6(1)(b) GDPR where you would become the contracting party yourself. Otherwise, for example if you write on behalf of a business, it is Art. 6(1)(f) GDPR. Our legitimate interest is to build business contacts and put the events together with care.</p>
<p>The form does not sign you up for a newsletter. We do not sell your data or pass it on for advertising.</p>
<h2>3. Required details</h2>
<p>You are not obliged to give us any data. Without your name, email address, phone number and what you would like to do, however, we cannot handle your enquiry. All other fields are optional.</p>
<h2>4. Who receives the data</h2>
<ul>
<li><b>Google Ireland Limited, Dublin:</b> The form is sent to us as an email through Google Apps Script in our Google Workspace account. Google processes the details on our behalf (Art. 28 GDPR). For technical reasons, Google also receives your IP address when you send the form.</li>
<li><b>INWX GmbH &amp; Co. KG, Berlin:</b> Our mailbox support@craftkai.com is hosted there. INWX also processes the data on our behalf.</li>
<li><b>GitHub, Inc., San Francisco, USA:</b> GitHub delivers this page (GitHub Pages) and stores visitors' IP addresses for security reasons. The legal basis is our legitimate interest in running the page securely and reliably (Art. 6(1)(f) GDPR). What you enter in the form does not go to GitHub.</li>
</ul>
<p>Within Craftkai, only the people who look after the events and the studio see your details.</p>
<h2>5. Transfers to the USA</h2>
<p>Google and GitHub may process data in the USA. Where the recipient is certified under the EU-US Data Privacy Framework, the European Commission's adequacy decision applies (Art. 45 GDPR). Otherwise, standard contractual clauses apply (Art. 46 GDPR).</p>
<h2>6. How long we keep the data</h2>
<p>If we do not end up working together, we delete your details no later than twelve months after our last contact. If a contract is concluded, statutory retention periods apply, in particular under section 147 of the German Fiscal Code and section 257 of the German Commercial Code.</p>
<h2>7. Cookies and fonts</h2>
<p>This page sets no cookies and does not track visits. The fonts are stored on the page itself and are not loaded from Google.</p>
<h2>8. Your rights</h2>
<p>You have the right of access (Art. 15 GDPR), rectification (Art. 16), erasure (Art. 17), restriction of processing (Art. 18) and data portability (Art. 20).</p>
<p><b>Right to object (Art. 21 GDPR): where we process your data on the basis of legitimate interests, you can object at any time on grounds relating to your particular situation. You can object to use for direct marketing at any time without giving reasons.</b></p>
<p>A short message to support@craftkai.com is enough. You can also complain to a supervisory authority. The one responsible for us is the Berlin Commissioner for Data Protection and Freedom of Information, Alt-Moabit 59-61, 10555 Berlin, <a href="https://www.datenschutz-berlin.de">www.datenschutz-berlin.de</a>.</p>
<p>There is no automated decision-making within the meaning of Art. 22 GDPR. People decide who takes part in the events.</p>
<p>The website craftkai.com has its own <a href="https://craftkai.com/datenschutz">privacy policy</a>.</p>"""),
}
PF = {("de","start"):"", ("en","start"):"en/", ("de","ds"):"datenschutz/", ("en","ds"):"en/privacy/"}

def rahmen(l, art, titel, beschr, inhalt, ende=""):
    t = T[l]; hier = PF[l, art]; r = "../" * hier.count("/"); e = html.escape
    zu = lambda ll, aa: (r + PF[ll, aa] + IX) or "./"
    spr = "".join(f'<a href="{zu(x, art)}" lang="{x}" hreflang="{x}"{" aria-current=page" if x == l else ""}>{x.upper()}</a>' for x in ("de", "en"))
    alt = "".join(f'<link rel="alternate" hreflang="{x}" href="https://join.craftkai.com/{PF[x, art]}">' for x in ("de", "en"))
    such = f'<meta name="claude:search" content="{e(beschr)}">' if a.vorschau else ""
    seite = f'''<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titel)}</title>{such}
<meta name="description" content="{e(beschr)}">
<link rel="canonical" href="https://join.craftkai.com/{hier}">{alt}
<meta property="og:title" content="{e(titel)}"><meta property="og:description" content="{e(beschr)}"><meta property="og:type" content="website"><meta property="og:url" content="https://join.craftkai.com/{hier}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23f3eee5'/%3E%3Ctext x='16' y='24' font-family='serif' font-size='23' text-anchor='middle' fill='%23a96f45'%3E%E4%BC%9A%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{r}stil.css">
</head>
<body>
{f'<a class="sprung" href="#vorstellen">{t["sprung"]}</a>' if art == "start" else ""}
<header class="kopf"><a class="logo" href="https://craftkai.com/" aria-label="{t["start"]}"><small>{t["club"]}</small>Craftkai<i lang="ja">会</i></a><nav class="menue" aria-label="{t["menue"]}">{"".join(f'<a href="https://craftkai.com{u}">{n}</a>' for n, u in t["nav"])}</nav><nav class="sprache" aria-label="{t["sprwahl"]}">{spr}</nav></header>
{inhalt}
<footer class="fuss"><b>Craftkai.com</b><a href="https://craftkai.com/">Website</a><a href="https://craftkai.com/impressum">{t["imp"]}</a><a href="{zu(l, "ds")}">{t["priv"]}</a></footer>
{ende.replace("{r}", r)}
</body>
</html>
'''
    z = AUS / hier / "index.html"; z.parent.mkdir(parents=True, exist_ok=True); z.write_text(re.sub(r"(§|Art\.|Abs\.|lit\.) (?=\w)", "\\1\u00a0", seite), encoding="utf-8")

EING = dict(vorname='type="text" autocomplete="given-name" maxlength="80"', nachname='type="text" autocomplete="family-name" maxlength="80"', handwerk='type="text" autocomplete="off" maxlength="300"',
  email='type="email" inputmode="email" autocomplete="email" maxlength="120"', telefon='type="tel" autocomplete="tel" maxlength="40"', web='type="text" inputmode="url" autocomplete="url" maxlength="300"')
FREI = ("handwerk", "web")
for l, t in T.items():
    def luecke(k):
        fehl = "" if k in FREI else f'<small class="fehltext" id="f-{k}" hidden></small>'
        return f'<span class="l w-{k}"><input id="{k}" name="{k}" {EING[k]} aria-labelledby="h-{k}"{"" if k in FREI else f" required aria-describedby=f-{k}"}><small id="h-{k}">{t["cap"][k]}</small>{fehl}</span>'
    def kreuze(n, ks):
        fehl = '<small class="fehltext" id="f-was" hidden></small>' if n == "was" else ""
        return f'<fieldset><legend>{t[n + "L"]}</legend>' + " ".join(f'<label class="k"><input type="checkbox" name="{n}" id="{n}-{k}" value="{k}"><span>{t[n][k]}</span></label>' for k in ks) + fehl + "</fieldset>"
    satz = t["satz"].format(was=kreuze("was", WAS), wann=kreuze("wann", WANN), **{k: luecke(k) for k in EING})
    satz = re.sub(r"(</span>)([.])", r"\1", satz)  # kein Punkt hinter einer Lücke am Satzende
    ds = ("datenschutz/" if l == "de" else "privacy/") + IX
    abs_ = lambda xs: "".join(f"<p>{x}</p>" for x in xs)
    inhalt = f'''<div class="leiste"><b>{t["leisteB"]}</b><span>{html.escape(t["leiste"])}</span></div>
<main>
<section class="ein"><h1>{t["h1"]}</h1><p class="senkrecht" lang="ja">手でつくる人を、<br>探しています。</p><div class="wort">{abs_(t["wort"])}</div><dl class="orte">{"".join(f"<div><dt>{m}</dt><dd>{o}</dd></div>" for m, o in t["orte"])}</dl></section>
<section class="blatt" id="vorstellen" aria-label="{t["senden"]}">
<div class="gruss-ja" id="gruss"><small>{t["hajime"]}</small><b lang="ja">はじめまして</b></div>
<form id="f" novalidate data-ziel="{html.escape(a.ziel or "")}">
<div class="satz">{satz}</div>
<div class="falle" aria-hidden="true"><input id="firma2" name="firma2" type="text" tabindex="-1" autocomplete="off"></div>
<div class="ab"><p class="fehltext" id="fehler" role="alert" hidden></p><button class="knopf" id="senden" type="submit">{t["senden"]}</button>
<div class="recht"><p>{t["unver"]}</p><p>{t["ds"]} <a href="{ds}">{t["dsl"]}</a>.</p><p>{t["b2b"]}</p></div></div>
</form>
<div class="ergebnis" id="ergebnis" tabindex="-1" aria-live="polite" hidden></div>
<noscript><p class="fehltext">{t["nojs"]} support@craftkai.com</p></noscript>
</section>
<div class="rest">{"".join(f"<section><h2>{h}</h2>{abs_(p)}</section>" for h, p in t["rest"])}</div>
</main>'''
    js = json.dumps(t["js"], ensure_ascii=False).replace("<", "\\u003c")
    rahmen(l, "start", t["titel"] + " · Craftkai", t["beschr"], inhalt, f'<script type="application/json" id="texte">{js}</script><script src="{{r}}formular.js"></script>')
    ti, stand, txt = RECHT[l]
    rahmen(l, "ds", ti + " · Craftkai", ti + ", join.craftkai.com", f'<main class="text"><h1>{ti}</h1><p>{stand}</p>{txt}</main>')

if not a.vorschau:
    (AUS / "CNAME").write_text("join.craftkai.com")
    (AUS / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://join.craftkai.com/sitemap.xml\n")
    (AUS / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://join.craftkai.com/{p}</loc></url>" for p in PF.values()) + "</urlset>\n")
print("fertig:", AUS)
