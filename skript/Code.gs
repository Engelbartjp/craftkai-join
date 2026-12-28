/**
 * Craftkai Join: nimmt das Formular von join.craftkai.com an und schickt es als E-Mail.
 * Google Apps Script. Bereitstellen als Web-App: „Ausführen als: Ich“, „Zugriff: Jeder“.
 * Bitte im Google-Workspace-Konto anlegen (igamilab.com), nicht im privaten Gmail: nur dort gilt der Vertrag zur Auftragsverarbeitung.
 * Das Skript darf nur E-Mails senden. Es liest kein Postfach und speichert keine Angaben.
 */
var EMPFAENGER = 'support@craftkai.com';
var BETREFF = 'Workshop Producer Interessent';
var MAX_PRO_TAG = 80;
var MIN_MS = 4000; // so schnell füllt kein Mensch das Formular aus
var WAS = { ausstellen: 'Ausstellen', verkaufen: 'Verkaufen', workshop: 'Workshop geben' };
var WANN = { mai: 'Event Mai 2027', august: 'Event August 2027', herbst: 'Event Oktober / November 2027', oktober: 'Event Oktober 2027', november: 'Event November 2027', studio: 'Studio Berlin (ganzjährig)' };

function doPost(e) {
  try {
    var p = (e && e.parameter) || {};
    if (p.firma2) return antwort(true); // für Menschen unsichtbares Feld, nur Spam-Programme füllen es aus
    if (!(Number(p.zeit) >= MIN_MS)) return antwort(false);
    var vor = sauber(p.vorname, 80), nach = sauber(p.nachname, 80), mail = sauber(String(p.email || '').normalize('NFKC'), 120), tel = sauber(String(p.telefon || '').normalize('NFKC'), 40);
    var was = auswahl(p.was, WAS), wann = auswahl(p.wann, WANN), z = tel.replace(/\D/g, '').length;
    if (!vor || !nach || !was.length || z < 6 || z > 16) return antwort(false);
    if (!/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]{2,}$/.test(mail)) return antwort(false);
    var zeilen = ['Vorname: ' + vor, 'Nachname: ' + nach, 'E-Mail: ' + mail, 'Telefon: ' + tel, 'Möchte: ' + was.join(', '), 'Dabei: ' + (wann.join(', ') || 'noch offen')];
    var hw = sauber(p.handwerk, 600), web = sauber(p.web, 300);
    if (hw) zeilen.push('Handwerk/Kunst: ' + hw);
    if (web) zeilen.push('Website/Instagram: ' + web);
    zeilen.push('Sprache: ' + ({ en: 'Englisch', ja: 'Japanisch' }[p.sprache] || 'Deutsch'), '', 'Gesendet über join.craftkai.com. Auf „Antworten“ klicken genügt, die Mail geht direkt an die Person.');
    var speicher = CacheService.getScriptCache(), marke = 'j' + kurz(zeilen.join('|').toLowerCase());
    if (speicher.get(marke)) return antwort(true); // dieselbe Anfrage kam in den letzten 6 Stunden schon an
    if (!nochPlatz()) return antwort(false);
    MailApp.sendEmail({ to: EMPFAENGER, subject: BETREFF + ': ' + vor + ' ' + nach, body: zeilen.join('\n'), name: 'Craftkai Join', replyTo: mail });
    speicher.put(marke, '1', 21600);
    return antwort(true);
  } catch (err) {
    console.error(err);
    return antwort(false);
  }
}

function auswahl(s, erlaubt) { return String(s || '').split(',').filter(function (k, i, a) { return Object.prototype.hasOwnProperty.call(erlaubt, k) && a.indexOf(k) === i; }).map(function (k) { return erlaubt[k]; }); }

function sauber(s, max) { return String(s == null ? '' : s).replace(/[\u0000-\u001f\u007f\s]+/g, ' ').trim().slice(0, max); }

function kurz(s) { var a = 5381, b = 52711; for (var i = 0; i < s.length; i++) { a = (a * 33 ^ s.charCodeAt(i)) >>> 0; b = (b * 31 ^ s.charCodeAt(i)) >>> 0; } return a.toString(36) + b.toString(36); }

function nochPlatz() {
  var schloss = LockService.getScriptLock();
  schloss.waitLock(10000);
  try {
    var s = PropertiesService.getScriptProperties(), heute = new Date().toISOString().slice(0, 10), z = (s.getProperty('zaehler') || '').split('|'), n = z[0] === heute ? Number(z[1]) : 0;
    if (n >= MAX_PRO_TAG) return false;
    s.setProperty('zaehler', heute + '|' + (n + 1));
    return true;
  } finally { schloss.releaseLock(); }
}

function antwort(ok) { return ContentService.createTextOutput(JSON.stringify({ ok: ok })).setMimeType(ContentService.MimeType.JSON); }

/** Einmal von Hand starten: Google fragt nach der Erlaubnis zum Senden, danach kommt eine Testmail an. */
function testmail() { doPost({ parameter: { vorname: 'Test', nachname: 'Testmail', email: 'support@craftkai.com', telefon: '030 000000', was: 'ausstellen,verkaufen', wann: 'mai', sprache: 'de', zeit: '9999' } }); }
