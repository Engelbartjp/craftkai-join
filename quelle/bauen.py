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

WAS = ["ausstellen", "verkaufen", "workshop"]; WANN = ["mai", "august", "herbst", "studio"]
T = {
"de": dict(
  titel="Mitmachen bei den Craftkai-Events 2027", beschr="Craftkai sucht Leute, die mit den Händen arbeiten, für die Events im Mai, August, Oktober und November 2027 in Berlin, Frankfurt und Hamburg. Stell Dich kurz vor.",
  hin="Gleich vorstellen", sprung="Direkt zur Vorstellung", club="Gemeinschaft der Handwerker", sprwahl="Sprache", menue="Craftkai", start="Zur Startseite von Craftkai",
  nav=[("Start","/"),("Artikel","/articles"),("Workshops","/workshops"),("Produkte","/products"),("Dienste","/services")],
  leisteB="Events 2027", leiste="Handwerk aus Japan und Europa in Berlin, Frankfurt & Hamburg",
  h1="Wir suchen Leute, die mit den Händen arbeiten.",
  wort=["Auch 2027 kannst Du bei Craftkai Handwerk und Kunst aus Japan und Europa entdecken, kaufen und selbst ausprobieren.",
        "Beim ersten Mal, im Oktober 2026 in Berlin, waren 12 Workshop-Produzenten und 26 Aussteller dabei, darunter auch Handwerker aus Japan. Die Besucher waren begeistert.",
        "Das „kai“ in Craftkai kommt vom japanischen Zeichen <span lang=\"ja\">会</span> und steht für das Zusammenkommen von Menschen.",
        "Wir bringen Leute aus verschiedenen Handwerken und Ländern zusammen, die Können, Wissen und Kultur miteinander teilen. Davon sollen Aussteller und Besucher gleichermaßen etwas haben.",
        "Eine Mappe oder Website brauchst Du nicht. Erzähl uns, was Dir an Deinem Handwerk wichtig ist, woran Du arbeitest und was dabei entsteht.",
        "Wir freuen uns darauf, Dich kennenzulernen."],
  orte=[("Mai","Berlin, Schwerpunkt Holz"),("August","Frankfurt"),("Oktober / November","Berlin und Hamburg")],
  satz="""<p class="gruss">Hallo Craftkai,</p>
<p>ich heiße {vorname} {nachname}</p>
<p>und mache {handwerk}</p>
{was}
{wann}
<p>Ihr erreicht mich unter {email} <span>oder</span> {telefon}</p>
<p>Mehr von mir gibt es hier: {web}</p>""",
  cap=dict(vorname="Vorname", nachname="Nachname, kein Künstlername", handwerk="Dein Handwerk oder Deine Kunst (freiwillig)", email="E-Mail", telefon="Telefon", web="Website oder Instagram (freiwillig)"),
  wasL="Ich wäre gerne dabei und möchte", was=dict(ausstellen="ausstellen", verkaufen="verkaufen", workshop="einen Workshop geben"),
  wannL="Am liebsten", wann=dict(mai="im Mai", august="im August", herbst="im Oktober / November", studio="zwischendurch im Craftkai Studio in Berlin"),
  senden="Vorstellung abschicken",
  unver="Das ist unverbindlich und kostet nichts. Die Konditionen für die Events besprechen wir vorher mit Dir.",
  b2b="Diese Seite richtet sich an Betriebe, Selbstständige und freiberuflich Tätige, auch im Nebenerwerb (§ 14 BGB).",
  ds="Craftkai nutzt Deine Angaben nur, um Dich zu Deiner Anfrage per E-Mail oder Telefon zu kontaktieren und die Events zu planen (Art. 6 Abs. 1 lit. b und f DSGVO). Der Nutzung kannst Du jederzeit widersprechen: join@craftkai.com. Alles Weitere steht in den",
  dsl="Datenschutzhinweisen für Geschäftskontakte",
  rest=[("Was danach passiert",["Wir lesen jede Vorstellung selbst und melden uns per E-Mail oder Telefon. Dann reden wir darüber, was Du mitbringst, welches Event passt und was Du dafür brauchst.","Die genauen Tage und Orte sagen wir Dir, sobald sie feststehen."]),
        ("Unser Studio in Berlin",["Zwischen den Events kannst Du unser Studio nutzen, zum Beispiel für einen eigenen Workshop. Hast Du etwas, das wir zusammen vermarkten können, dann schreib es dazu."])],
  imp="Impressum", priv="Datenschutz",
  nojs="Zum Abschicken braucht Dein Browser JavaScript. Du kannst uns auch direkt schreiben:",
  js=dict(betreff="Workshop Producer Interessent", offen="noch offen", was=dict(ausstellen="Ausstellen", verkaufen="Verkaufen", workshop="Workshop geben"), wann=dict(mai="Event Mai 2027", august="Event August 2027", herbst="Event Oktober / November 2027", studio="Studio Berlin (ganzjährig)"),
    fehlt="Da fehlt noch etwas, die Stellen sind rot markiert.", fehler=dict(vorname="Bitte Vornamen eintragen", nachname="Bitte Nachnamen eintragen", email="Bitte E-Mail-Adresse prüfen", telefon="Bitte Nummer prüfen", was="Bitte mindestens eins ankreuzen"),
    sendet="Wird gesendet", dankeH="Danke, {n}!", dankeT="Deine Vorstellung ist bei uns angekommen. Wir lesen sie und melden uns per E-Mail oder Telefon bei Dir.", nochmal="Noch jemanden vorstellen",
    vorschauH="Vorschau: Es wurde nichts gesendet", vorschauT="So sieht die Mail aus, die später ankommt:", panneH="Das Senden hat nicht geklappt", panneT="Versuche es bitte noch einmal, oder schick uns den Text direkt an", kopieren="Text kopieren", kopiert="Kopiert")),
"en": dict(
  titel="Take part in the Craftkai events 2027", beschr="Craftkai is looking for people who work with their hands for its events in Berlin, Frankfurt and Hamburg in May, August, October and November 2027. Introduce yourself in a few lines.",
  hin="Introduce yourself", sprung="Skip to the introduction", club="Community of makers", sprwahl="Language", menue="Craftkai", start="Go to the Craftkai homepage",
  nav=[("Home","/"),("Articles","/articles"),("Workshops","/workshops"),("Products","/products"),("Services","/services")],
  leisteB="Events 2027", leiste="Craft from Japan and Europe in Berlin, Frankfurt & Hamburg",
  h1="We are looking for people who work with their hands.",
  wort=["In 2027, Craftkai will once again provide an opportunity to discover, purchase and experience craftsmanship and art from Japan and Europe.",
        "Our inaugural edition, held in Berlin in October 2026, welcomed artisans from Japan and received very positive feedback from our visitors.",
        "The word “kai” in Craftkai comes from the Japanese character <span lang=\"ja\">会</span>, meaning a gathering of people.",
        "By bringing together practitioners from different disciplines and across borders, we aim to create a platform for sharing skills, knowledge and culture, fostering meaningful exchange for both exhibitors and visitors.",
        "A portfolio or website is not a prerequisite for applying. We would be delighted to learn more about your approach to craftsmanship, your creative practice and your work.",
        "We look forward to welcoming new participants and building new connections."],
  orte=[("May","Berlin, with a focus on wood"),("August","Frankfurt"),("October / November","Berlin and Hamburg")],
  satz="""<p class="gruss">Hello Craftkai,</p>
<p>my name is {vorname} {nachname}</p>
<p>and I make {handwerk}</p>
{was}
{wann}
<p>You can reach me at {email} <span>or</span> {telefon}</p>
<p>There is more of my work here: {web}</p>""",
  cap=dict(vorname="First name", nachname="Last name, not an artist name", handwerk="Your craft or art (optional)", email="Email", telefon="Phone", web="Website or Instagram (optional)"),
  wasL="I would like to take part and", was=dict(ausstellen="exhibit", verkaufen="sell", workshop="run a workshop"),
  wannL="Preferably", wann=dict(mai="in May", august="in August", herbst="in October / November", studio="in between, at our studio in Berlin"),
  senden="Send introduction",
  unver="This is free and not binding. We will go through the terms for the events with you beforehand.",
  b2b="This page is for businesses, the self-employed and freelancers, including those working part-time (section 14 of the German Civil Code).",
  ds="Craftkai uses your details only to contact you about your enquiry by email or phone and to plan the events (Art. 6(1)(b) and (f) GDPR). You can object at any time: join@craftkai.com. Everything else is in our",
  dsl="privacy notice for business contacts",
  rest=[("What happens next",["We read every introduction ourselves and get in touch by email or phone. Then we talk about what you would bring, which event suits you and what you need for it.","We will tell you the exact dates and venues as soon as they are fixed."]),
        ("Our studio in Berlin",["Between events you can use our studio, for example for a workshop of your own. If you have something we could market together, mention it in your introduction."])],
  imp="Legal notice", priv="Privacy",
  nojs="Sending needs JavaScript. You can also write to us directly:",
  js=dict(betreff="Workshop Producer Interessent", offen="noch offen", was=dict(ausstellen="Ausstellen", verkaufen="Verkaufen", workshop="Workshop geben"), wann=dict(mai="Event Mai 2027", august="Event August 2027", herbst="Event Oktober / November 2027", studio="Studio Berlin (ganzjährig)"),
    fehlt="Something is missing, we have marked it in red.", fehler=dict(vorname="Please add your first name", nachname="Please add your last name", email="Please check your email", telefon="Please check the number", was="Please tick at least one"),
    sendet="Sending", dankeH="Thank you, {n}!", dankeT="Your introduction has reached us. We will read it and get in touch by email or phone.", nochmal="Introduce someone else",
    vorschauH="Preview: nothing was sent", vorschauT="This is the email that will arrive later:", panneH="Sending did not work", panneT="Please try again, or send us the text directly at", kopieren="Copy text", kopiert="Copied")),
"ja": dict(
  titel="2027年イベント 参加のご案内", beschr="Craftkaiは2027年5月・8月・10月・11月に、日本とヨーロッパの手しごとのイベントをベルリン、フランクフルト、ハンブルクで開きます。作品の展示や販売、ワークショップで参加してみませんか。まずは気軽に自己紹介をお送りください。",
  hin="自己紹介を書く", sprung="自己紹介フォームへ", club="職人のコミュニティ", sprwahl="言語", menue="Craftkai", start="Craftkaiのトップページへ",
  nav=[("ホーム","/"),("記事","/articles"),("ワークショップ","/workshops"),("商品","/products"),("サービス","/services")],
  leisteB="2027年イベント", leiste="日本とヨーロッパの手しごとを、ベルリン・フランクフルト・ハンブルクで",
  h1="<span>2027年のイベントで、</span><span>ご一緒しませんか。</span>",
  wort=["2027年も、日本とヨーロッパの工芸やアートを「見る・購入する・体験する」機会として、Craftkaiを開催いたします。",
        "2026年10月にベルリンで開催した第1回では、日本からも職人の方々にご参加いただき、多くの来場者の皆様からご好評をいただきました。",
        "Craftkaiの「kai」は、人々が集う「会」を意味しています。",
        "分野や国境を越え、ものづくりに携わる方々が集い、技術や知識、文化を共有する場として、出展者と来場者の双方にとって実りある交流の機会となることを目指しております。",
        "ご応募にあたり、作品集やウェブサイトの有無は問いません。皆様のものづくりに対する思いや、日頃の活動、作品について、ぜひお聞かせください。",
        "皆様との新たな出会いを楽しみにしております。"],
  orte=[("5月","ベルリン（木工中心）"),("8月","フランクフルト"),("10月／11月","ベルリン、ハンブルク")],
  satz="""<p>名前は {nachname} {vorname} です。</p>
<p>{handwerk} を手がけています。</p>
{was}
{wann}
<p>連絡先は {email} <span>と</span> {telefon} です。</p>
<p>作品はこちらでご覧いただけます。 {web}</p>""",
  cap=dict(vorname="名", nachname="姓（本名）", handwerk="つくるもの、技法など（任意）", email="メールアドレス", telefon="電話番号", web="ウェブサイトまたはInstagram（任意）"),
  wasL="イベントでやってみたいこと", was=dict(ausstellen="展示", verkaufen="販売", workshop="ワークショップ"),
  wannL="希望の時期", wann=dict(mai="5月", august="8月", herbst="10月／11月", studio="イベントのない時期に、ベルリンのスタジオで"),
  senden="自己紹介を送る",
  unver="自己紹介の送信に費用はかからず、参加のお約束になるものでもありません。イベントの参加条件については、事前に個別にお話しします。",
  b2b="このページは、事業者、個人事業主、フリーランスの方（副業を含む）を対象としています（ドイツ民法第14条）。",
  ds="いただいた情報は、お問い合わせに関するメールまたは電話でのご連絡と、イベントの企画のためにのみ使用します（GDPR第6条1項b・f）。情報の利用に異議がある場合は、いつでも join@craftkai.com までお申し出ください。詳しくは", dsn="をご覧ください。",
  dsl="個人情報の取り扱いについて（事業者の方へ）",
  rest=[("お送りいただいたあとは",["お送りいただいた内容は、私たちが一通ずつ拝見し、メールまたは電話でご連絡します。そのうえで、どんな作品や内容で参加していただくか、どのイベントがよいか、何が必要かを、ご相談させてください。","詳しい日程と会場は、決まり次第お知らせします。"]),
        ("ベルリンのスタジオ",["イベント開催期間以外にも、ワークショップやその他の活動の場として、私たちのスタジオをご利用いただけます。","また、作品や製品の販売、情報発信など、継続的な連携や協業の可能性についても、ご提案がございましたら、併せてお聞かせください。"])],
  imp="運営者情報", priv="個人情報の取り扱い",
  nojs="送信にはJavaScriptが必要です。メールでもご連絡いただけます：",
  js=dict(betreff="Workshop Producer Interessent", offen="noch offen", was=dict(ausstellen="Ausstellen", verkaufen="Verkaufen", workshop="Workshop geben"), wann=dict(mai="Event Mai 2027", august="Event August 2027", herbst="Event Oktober / November 2027", studio="Studio Berlin (ganzjährig)"),
    fehlt="未入力の項目、または確認が必要な項目があります。赤く表示されたところをご覧ください。", fehler=dict(vorname="名を入力してください", nachname="姓を入力してください", email="メールアドレスをご確認ください", telefon="電話番号をご確認ください", was="一つ以上選んでください"),
    sendet="送信中", dankeH="{nn}様、ありがとうございます。", dankeT="自己紹介が届きました。拝見したうえで、メールまたは電話でご連絡します。", nochmal="別の方を紹介する",
    vorschauH="プレビュー：まだ送信されていません", vorschauT="実際には、次のメールが届きます：", panneH="送信できませんでした", panneT="お手数ですが、もう一度お試しいただくか、下の本文を次の宛先までお送りください：", kopieren="本文をコピー", kopiert="コピーしました")),
}
RECHT = {
"de": ("Datenschutzhinweise für Geschäftskontakte", "Stand: 28. Dezember 2026", """
<p>Diese Hinweise gelten für join.craftkai.com. Die Seite richtet sich an Betriebe, Selbstständige und freiberuflich Tätige (Unternehmer nach § 14 BGB). Auch im geschäftlichen Kontakt sind Dein Name, Deine E-Mail-Adresse und Deine Telefonnummer personenbezogene Daten. Deshalb informieren wir Dich hier nach Art. 13 DSGVO.</p>
<h2>1. Wer verantwortlich ist</h2>
<p>Tomoko Engelbart-Igami, IgamiLab<br>Chausseestraße 41b, 10115 Berlin, Deutschland<br>E-Mail: join@craftkai.com<br>Telefon: 030 3435-9582</p>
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
<li><b>INWX GmbH &amp; Co. KG, Berlin:</b> Dort liegt unser Postfach join@craftkai.com. Auch INWX verarbeitet die Daten in unserem Auftrag.</li>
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
<p>Eine kurze Nachricht an join@craftkai.com genügt. Du kannst Dich außerdem bei einer Aufsichtsbehörde beschweren. Für uns zuständig ist die Berliner Beauftragte für Datenschutz und Informationsfreiheit, Alt-Moabit 59-61, 10555 Berlin, <a href="https://www.datenschutz-berlin.de">www.datenschutz-berlin.de</a>.</p>
<p>Eine automatisierte Entscheidung im Sinne von Art. 22 DSGVO findet nicht statt. Über die Teilnahme an den Events entscheiden Menschen.</p>
<p>Für die Website craftkai.com gilt deren eigene <a href="https://craftkai.com/datenschutz">Datenschutzerklärung</a>.</p>"""),
"en": ("Privacy notice for business contacts", "As of 28 December 2026. If the two versions differ, the German version applies.", """
<p>This notice applies to join.craftkai.com. The page is for businesses, the self-employed and freelancers (entrepreneurs under section 14 of the German Civil Code). Your name, email address and phone number are personal data in a business context too, so we are informing you here under Art. 13 GDPR.</p>
<h2>1. Who is responsible</h2>
<p>Tomoko Engelbart-Igami, IgamiLab<br>Chausseestraße 41b, 10115 Berlin, Germany<br>Email: join@craftkai.com<br>Phone: +49 30 3435-9582</p>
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
<li><b>INWX GmbH &amp; Co. KG, Berlin:</b> Our mailbox join@craftkai.com is hosted there. INWX also processes the data on our behalf.</li>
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
<p>A short message to join@craftkai.com is enough. You can also complain to a supervisory authority. The one responsible for us is the Berlin Commissioner for Data Protection and Freedom of Information, Alt-Moabit 59-61, 10555 Berlin, <a href="https://www.datenschutz-berlin.de">www.datenschutz-berlin.de</a>.</p>
<p>There is no automated decision-making within the meaning of Art. 22 GDPR. People decide who takes part in the events.</p>
<p>The website craftkai.com has its own <a href="https://craftkai.com/datenschutz">privacy policy</a>.</p>"""),
"ja": ("個人情報の取り扱いについて（事業者の方へ）", "2026年12月28日現在。ドイツ語版と内容が異なる場合は、ドイツ語版が優先します。", """
<p>このご案内は join.craftkai.com に適用されます。このページは、事業者、個人事業主、フリーランスの方（ドイツ民法第14条の事業者）を対象としています。仕事上のやり取りであっても、お名前、メールアドレス、電話番号は個人データにあたります。そのため、GDPR（EU一般データ保護規則）第13条に基づいてご説明します。</p>
<h2>1. 個人データの管理者</h2>
<p>Tomoko Engelbart-Igami, IgamiLab<br>Chausseestraße 41b, 10115 Berlin, Germany<br>メール：join@craftkai.com<br>電話：+49 30 3435-9582</p>
<p>法律上の義務がないため、データ保護オフィサー（DPO）は選任していません。</p>
<h2>2. フォームで扱う情報</h2>
<p>ご入力いただいた姓、名、メールアドレス、電話番号、希望する参加内容を扱います。ご記入があれば、希望するイベント、つくっているもの、ウェブサイトやInstagramも扱います。このほか、選択された言語と、入力にかかった時間（迷惑送信を防ぐため）も受け取ります。</p>
<p>情報は次の目的で使用します。</p>
<ul><li>お問い合わせの内容を確認し、メールまたは電話でご連絡するため</li><li>イベントの参加者を選び、イベントを企画するため</li><li>スタジオの利用を希望された場合に、そのご相談をするため</li></ul>
<p>ご本人が契約の当事者になることを希望される場合、法的根拠はGDPR第6条1項bです。事業者に代わってご記入いただく場合などは、GDPR第6条1項fです。私たちの正当な利益は、仕事上のつながりをつくり、イベントを丁寧に準備することにあります。</p>
<p>このフォームから、ニュースレターに登録されることはありません。情報を販売したり、広告のために第三者へ渡したりすることもありません。</p>
<h2>3. 必須の項目</h2>
<p>情報を提供する義務はありません。ただし、お名前、メールアドレス、電話番号、希望する参加内容がない場合は、お問い合わせに対応できません。そのほかの項目は任意です。</p>
<h2>4. 情報を受け取る相手</h2>
<ul>
<li><b>Google Ireland Limited（ダブリン）：</b>フォームの内容は、私たちのGoogle WorkspaceアカウントのGoogle Apps Scriptを通じて、メールで届きます。Googleは私たちの委託を受けて情報を処理します（GDPR第28条）。送信時には、技術上の理由からIPアドレスもGoogleに伝わります。</li>
<li><b>INWX GmbH &amp; Co. KG（ベルリン）：</b>join@craftkai.com のメールボックスを管理しています。INWXも、私たちの委託を受けて情報を処理します。</li>
<li><b>GitHub, Inc.（米国サンフランシスコ）：</b>このページを配信しており（GitHub Pages）、安全のために訪問者のIPアドレスを保存します。法的根拠は、ページを安全かつ安定して運営するという私たちの正当な利益です（GDPR第6条1項f）。フォームの内容がGitHubに送られることはありません。</li>
</ul>
<p>Craftkaiの中では、イベントとスタジオの担当者だけが内容を見ます。</p>
<h2>5. 米国への移転</h2>
<p>GoogleとGitHubでは、データが米国で処理されることがあります。受け取る企業がEU-USデータプライバシーフレームワークの認証を受けている場合は、欧州委員会の十分性認定が適用されます（GDPR第45条）。それ以外の場合は、標準契約条項が適用されます（GDPR第46条）。</p>
<h2>6. 保存期間</h2>
<p>お仕事をご一緒するに至らなかった場合は、最後のご連絡から12か月以内に情報を削除します。契約を結んだ場合は、法律で定められた保存期間が適用されます（特にドイツ租税通則法第147条、ドイツ商法第257条）。</p>
<h2>7. クッキーとフォント</h2>
<p>このページはクッキーを使用せず、アクセス解析も行いません。フォントはこのサイト内に保存しており、Googleからは読み込みません。</p>
<h2>8. ご本人の権利</h2>
<p>開示（GDPR第15条）、訂正（第16条）、消去（第17条）、処理の制限（第18条）、データポータビリティ（第20条）を求める権利があります。</p>
<p><b>異議を申し立てる権利（GDPR第21条）：正当な利益に基づくデータの処理に対しては、ご自身の特別な状況に関する理由により、いつでも異議を申し立てることができます。ダイレクトマーケティングのための利用に対しては、理由を示すことなく、いつでも異議を申し立てることができます。</b></p>
<p>join@craftkai.com まで簡単なメールをお送りいただくだけで結構です。監督機関に苦情を申し立てることもできます。管轄の監督機関は次のとおりです。Berliner Beauftragte für Datenschutz und Informationsfreiheit, Alt-Moabit 59-61, 10555 Berlin, <a href="https://www.datenschutz-berlin.de">www.datenschutz-berlin.de</a></p>
<p>GDPR第22条にいう、自動化された意思決定は行いません。イベントへの参加については、人が判断します。</p>
<p>craftkai.com のウェブサイトには、別の<a href="https://craftkai.com/datenschutz">プライバシーポリシー</a>があります。</p>"""),
}
PF = {("de","start"):"", ("en","start"):"en/", ("de","ds"):"datenschutz/", ("en","ds"):"en/privacy/", ("ja","start"):"ja/", ("ja","ds"):"ja/privacy/"}

def rahmen(l, art, titel, beschr, inhalt, ende=""):
    t = T[l]; hier = PF[l, art]; r = "../" * hier.count("/"); e = html.escape
    zu = lambda ll, aa: (r + PF[ll, aa] + IX) or "./"
    spr = "".join(f'<a href="{zu(x, art)}" lang="{x}" hreflang="{x}"{" aria-current=page" if x == l else ""}>{x.upper()}</a>' for x in ("de", "en", "ja"))
    alt = "".join(f'<link rel="alternate" hreflang="{x}" href="https://join.craftkai.com/{PF[x, art]}">' for x in ("de", "en", "ja"))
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
    ds = ("datenschutz/" if l == "de" else "privacy/") + IX
    abs_ = lambda xs: "".join(f"<p>{x}</p>" for x in xs)
    inhalt = f'''<div class="leiste"><b>{t["leisteB"]}</b><span>{html.escape(t["leiste"])}</span></div>
<main>
<section class="ein"><h1>{t["h1"]}</h1><a class="knopf zumformular" href="#vorstellen">{t["hin"]}</a><div class="wort">{abs_(t["wort"])}</div><dl class="orte">{"".join(f"<div><dt>{m}</dt><dd>{o}</dd></div>" for m, o in t["orte"])}</dl></section>
<section class="blatt" id="vorstellen" aria-label="{t["senden"]}">
<form id="f" novalidate data-ziel="{html.escape(a.ziel or "")}">
<div class="satz">{satz}</div>
<div class="falle" aria-hidden="true"><input id="firma2" name="firma2" type="text" tabindex="-1" autocomplete="off"></div>
<div class="ab"><p class="fehltext" id="fehler" role="alert" hidden></p><button class="knopf" id="senden" type="submit">{t["senden"]}</button>
<div class="recht"><p>{t["unver"]}</p><p>{t["ds"]}{"" if l == "ja" else " "}<a href="{ds}">{t["dsl"]}</a>{t.get("dsn", ".")}</p><p>{t["b2b"]}</p></div></div>
</form>
<div class="ergebnis" id="ergebnis" tabindex="-1" aria-live="polite" hidden></div>
<noscript><p class="fehltext">{t["nojs"]} join@craftkai.com</p></noscript>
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
# Japanische Schrift: nur die Zeichen, die auf den Seiten vorkommen (braucht Noto CJK und fonttools, sonst bleibt der alte Stand)
try:
    import subprocess
    alles = "".join(p.read_text("utf-8") for p in AUS.rglob("*.html"))
    gross = (AUS / "ja/index.html").read_text("utf-8") + "".join(re.findall(r"<h[12]>.*?</h[12]>", alles))
    gross = re.sub(r'<div class="(wort|recht)">.*?</div>|<div class="rest">.*?</main>', lambda m: "".join(re.findall(r"<h2>.*?</h2>", m[0])), gross, flags=re.S)
    nur = lambda x: "".join(sorted({c for c in x if ord(c) > 0x2E7F}))
    for quelle, ziel, nr, zeichen in (("NotoSerifCJK-Regular", "noto-serif-jp-voll", 0, nur(gross) + "会"), ("NotoSansCJK-Regular", "noto-sans-jp-voll", 0, nur(alles))):
        subprocess.run(["pyftsubset", f"/usr/share/fonts/opentype/noto/{quelle}.ttc", f"--font-number={nr}", "--text=" + zeichen, "--layout-features=*", "--flavor=woff2", f"--output-file={AUS}/fonts/{ziel}.woff2"], check=True)
except Exception as f: print("Schrift nicht neu gebaut:", f)
print("fertig:", AUS)
