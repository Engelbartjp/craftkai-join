"""python3 test/test.py  prüft Formular, Mail, Fehlerfälle, Breiten und Links gegen den Testserver."""
import json, pathlib, re, shutil, subprocess, sys, tempfile, time, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright
W = pathlib.Path(__file__).resolve().parent.parent; B = "http://127.0.0.1:8932"
tmp = tempfile.mkdtemp(); shutil.copytree(W, tmp + "/w", ignore=shutil.ignore_patterns(".git"))
subprocess.run([sys.executable, tmp + "/w/quelle/bauen.py", "--ziel", B + "/exec"], check=True, stdout=subprocess.DEVNULL)
srv = subprocess.Popen(["node", str(W / "test/server.js"), tmp + "/w/docs"]); time.sleep(1)
hol = lambda p: urllib.request.urlopen(B + p).read().decode(); mails = lambda: json.loads(hol("/mails"))
def post(**k): return json.loads(urllib.request.urlopen(B + "/exec", urllib.parse.urlencode(k).encode()).read())["ok"]
n = 0; schlecht = 0
def ok(name, b):
    global n, schlecht; n += 1; schlecht += not b; print(("OK      " if b else "FEHLER  ") + name)
def fuell(p, vor="Änne", nach="Müller-Şahin", mail="aenne@example.org", tel="+49 (30) 1234-56"):
    for k, v in dict(vorname=vor, nachname=nach, email=mail, telefon=tel).items(): p.fill("#" + k, v)
try:
  with sync_playwright() as pw:
    br = pw.chromium.launch(); c = br.new_context(); p = c.new_page(); js = []; fremd = []
    p.on("pageerror", lambda e: js.append(str(e))); p.on("console", lambda m: m.type == "error" and js.append(m.text))
    p.on("request", lambda r: not r.url.startswith((B, "data:")) and fremd.append(r.url))
    p.goto(B + "/"); p.click("#senden")
    ok("leer: nichts gesendet, 5 Hinweise, Fokus auf Vorname", not mails() and p.locator(".fehltext:visible").count() == 6 and p.evaluate("document.activeElement.id") == "vorname")
    fuell(p, mail="aenne@example", tel="abc"); p.check("#was-ausstellen"); p.click("#senden")
    ok("falsche Mail und Telefon werden abgelehnt", p.locator("#f-email").is_visible() and p.locator("#f-telefon").is_visible() and not p.locator("#f-vorname").is_visible() and not mails())
    fuell(p); ok("Hinweise verschwinden beim Korrigieren", not p.locator("#f-email").is_visible() and not p.locator("#f-telefon").is_visible())
    p.check("#was-verkaufen"); p.check("#wann-mai"); p.check("#wann-studio"); p.fill("#handwerk", "Keramik,\nRaku & <b>Holz</b>"); p.fill("#web", "@aenne")
    p.wait_for_timeout(4100); p.click("#senden"); p.wait_for_selector("#ergebnis h2")
    m = mails(); ok("genau eine Mail an support@craftkai.com", len(m) == 1 and m[0]["to"] == "support@craftkai.com")
    ok("Betreff stimmt", m[0]["subject"] == "Workshop Producer Interessent: Änne Müller-Şahin"); ok("Antwort geht an die Person", m[0]["replyTo"] == "aenne@example.org")
    ok("alle Angaben in der Mail", all(x in m[0]["body"] for x in ["Vorname: Änne", "Nachname: Müller-Şahin", "Telefon: +49 (30) 1234-56", "Möchte: Ausstellen, Verkaufen", "Event Mai 2027, Studio Berlin", "Raku & <b>Holz</b>", "@aenne"]))
    ok("Danke mit Namen, Formular weg", "Danke, Änne!" in p.inner_text("#ergebnis") and "ありがとうございます" in p.inner_text("#ergebnis") and not p.locator("#gruss").is_visible() and not p.locator("#f").is_visible()); print("---\n" + m[0]["body"] + "\n---")
    p.click("#ergebnis button"); ok("Noch jemand: Formular ist leer", p.input_value("#vorname") == "" and not p.is_checked("#was-ausstellen"))
    fuell(p, vor="Schnell"); p.check("#was-workshop"); hol("/kaputt?1"); p.click("#senden"); p.wait_for_selector("#ergebnis h3"); hol("/kaputt?0")
    ok("Versand gestört: klare Meldung mit Mailadresse, Text bleibt", p.input_value("#vorname") == "Schnell" and p.locator("#ergebnis pre").is_visible() and "support@craftkai.com" in p.inner_text("#ergebnis") and p.is_enabled("#senden"))
    p.click("#senden"); p.wait_for_selector("#ergebnis h2"); ok("zweiter Versuch klappt", len(mails()) == 2)
    g = dict(vorname="A", nachname="B", email="a@b.de", telefon="030123456", was="verkaufen", wann="", zeit="9000")
    ok("Bot unter vier Sekunden: abgelehnt", not post(**{**g, "zeit": "500"}) and len(mails()) == 2)
    p.reload(); fuell(p, vor="Autofill", mail="auto@example.org"); p.check("#was-workshop"); p.click("#senden"); p.wait_for_selector("#ergebnis h2")
    ok("Mensch mit Autofill: kommt trotzdem an", len(mails()) == 3)
    ok("Bot-Feld: verworfen", post(**{**g, "firma2": "x"}) and len(mails()) == 3)
    ok("erfundene Auswahl: abgelehnt", not post(**{**g, "was": "constructor,quatsch"}) and len(mails()) == 3)
    post(**g); post(**g); ok("doppelte Anfrage kommt nur einmal", len(mails()) == 4)
    post(**{**g, "vorname": "X\r\nBcc: boese@x.de", "email": "c@d.de"}); ok("Zeilenumbruch wird entschärft", "Vorname: X Bcc" in mails()[-1]["body"] and "\n" not in mails()[-1]["subject"])
    p.goto(B + "/en/"); fuell(p, vor="Tom", mail="tom@example.org"); p.check("#was-workshop"); p.wait_for_timeout(4100); p.click("#senden"); p.wait_for_selector("#ergebnis h2")
    ok("Englisch: Danke und Mail auf Deutsch", "Thank you, Tom!" in p.inner_text("#ergebnis") and "Sprache: Englisch" in mails()[-1]["body"] and "Dabei: noch offen" in mails()[-1]["body"])
    p.goto(B + "/ja/"); fuell(p, vor="太郎", nach="山田", mail="ｔａｒｏ＠example.org", tel="０９０-１２３４-５６７８"); p.check("#was-verkaufen"); p.fill("#handwerk", "漆器"); p.wait_for_timeout(4100); p.click("#senden"); p.wait_for_selector("#ergebnis h2")
    m = mails()[-1]; ok("Japanisch: Dank an 山田様, Mail auf Deutsch, Vollbreite wird umgewandelt", "山田様" in p.inner_text("#ergebnis") and m["subject"].endswith(": 太郎 山田") and "Sprache: Japanisch" in m["body"] and "Telefon: 090-1234-5678" in m["body"] and m["replyTo"] == "taro@example.org")
    SEITEN = ["/", "/en/", "/ja/", "/datenschutz/", "/en/privacy/", "/ja/privacy/"]
    for w in (320, 360, 375, 390, 430, 768, 940, 1280, 1920):
      p.set_viewport_size({"width": w, "height": 800})
      for s in SEITEN:
        p.goto(B + s); ueb = p.evaluate("[...document.querySelectorAll('main *:not(svg *),header *,footer *')].filter(e=>e.offsetParent&&!e.closest('.falle')&&!e.closest('svg')&&(e.getBoundingClientRect().right>innerWidth+1||e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!='inline'&&e.clientWidth&&e.type!='checkbox')&&!e.matches('.einladung,.start')).map(e=>e.tagName+'.'+e.className+'#'+e.id).slice(0,4)")
        doc = p.evaluate("document.documentElement.scrollWidth>innerWidth")
        if ueb or doc: ok(f"Breite {w} {s}: {ueb} {doc}", False)
    ok("neun Breiten von 320 bis 1920 geprüft", True)
    for s in SEITEN:
      p.goto(B + s)
      for h in p.eval_on_selector_all("a[href]", "a=>a.map(x=>x.href)"):
        if h.startswith(B): ok_ = urllib.request.urlopen(h.split("#")[0]).status == 200; ok_ or ok("Link " + h, False)
      t = p.inner_text("body"); ok(f"keine Gedankenstriche {s}", not re.search("[–—]", t)); 
      kl = re.findall(r"\b(du|dir|dich|dein\w*)\b", t) if p.evaluate("document.documentElement.lang") == "de" else []; ok(f"Anrede groß {s}", not kl)
    ok("keine Skriptfehler", not js); ok("keine Verbindung zu fremden Servern", not fremd); ok("keine Cookies", not c.cookies())
    if js or fremd: print(js, fremd)
    br.close()
finally: srv.kill()
print(f"{n - schlecht} von {n} Prüfungen bestanden"); sys.exit(bool(schlecht))
