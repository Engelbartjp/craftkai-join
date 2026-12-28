(function () {
  "use strict";
  var f = document.getElementById("f"); if (!f) return;
  var T = JSON.parse(document.getElementById("texte").textContent);
  var ZIEL = f.dataset.ziel, AN = "support@craftkai.com", start = Date.now();
  var $ = function (id) { return document.getElementById(id); };
  var erg = $("ergebnis"), knopf = $("senden"), fehl = $("fehler");
  var TEXTE = ["vorname", "nachname", "email", "telefon", "handwerk", "web"];
  var MAIL = /^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]{2,}$/;

  function wert(k) { var s = $(k).value; if (k === "telefon" || k === "email") s = s.normalize("NFKC"); return s.replace(/\s+/g, " ").trim(); }
  function haken(n) { return Array.prototype.map.call(f.querySelectorAll('[name="' + n + '"]:checked'), function (e) { return e.value; }); }
  function telOk(s) { var z = s.replace(/\D/g, "").length; return /^[+\d][\d\s()\/.\-]*$/.test(s) && z >= 6 && z <= 16; }
  var PRUEF = {
    vorname: function () { return !!wert("vorname"); },
    nachname: function () { return !!wert("nachname"); },
    email: function () { return MAIL.test(wert("email")); },
    telefon: function () { return telOk(wert("telefon")); },
    was: function () { return haken("was").length > 0; }
  };

  function markiere(k, an) {
    var ziele = k === "was" ? f.querySelectorAll('[name="was"]') : [$(k)];
    ziele.forEach(function (e) { if (an) { e.setAttribute("aria-invalid", "true"); } else { e.removeAttribute("aria-invalid"); } });
    var h = $("f-" + k); h.hidden = !an; h.textContent = an ? T.fehler[k] : "";
    if ($("h-" + k)) $("h-" + k).hidden = an;
  }

  function zeilen() {
    var z = [["Vorname", wert("vorname")], ["Nachname", wert("nachname")], ["E-Mail", wert("email")], ["Telefon", wert("telefon")],
      ["Möchte", haken("was").map(function (k) { return T.was[k]; }).join(", ")],
      ["Dabei", haken("wann").map(function (k) { return T.wann[k]; }).join(", ") || T.offen],
      ["Handwerk/Kunst", wert("handwerk")], ["Website/Instagram", wert("web")]];
    return z.filter(function (p) { return p[1]; }).map(function (p) { return p[0] + ": " + p[1]; }).join("\n");
  }

  function betreff() { return T.betreff + ": " + wert("vorname") + " " + wert("nachname"); }

  function el(tag, text, cls) { var e = document.createElement(tag); if (text) e.textContent = text; if (cls) e.className = cls; return e; }
  function kopierKnopf(text) {
    var b = el("button", T.kopieren, "knopf zart"); b.type = "button";
    b.onclick = function () { if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () { b.textContent = T.kopiert; }, function () {}); };
    return b;
  }
  function zeige() { erg.hidden = false; erg.focus(); }

  function danke(vorname) {
    var h = el("h2", T.dankeH.replace("{nn}", wert("nachname")).replace("{n}", vorname)), b = el("button", T.nochmal, "knopf zart"); b.type = "button";
    b.onclick = function () { f.reset(); f.hidden = false; erg.hidden = true; start = Date.now(); f.querySelector("input").focus(); };
    var ja = el("p", "ありがとうございます。"); ja.lang = "ja";
    erg.replaceChildren(h, ja, el("p", T.dankeT), b);
    if (document.documentElement.lang === "ja") ja.remove();
    f.hidden = true; zeige();
  }
  function vorschau() {
    var pre = el("pre", "An: " + AN + "\nBetreff: " + betreff() + "\n\n" + zeilen());
    erg.replaceChildren(el("h3", T.vorschauH), el("p", T.vorschauT), pre); zeige();
  }
  function panne() {
    var t = zeilen(), a = el("a", AN), p = el("p", T.panneT + " ");
    a.href = "mailto:" + AN + "?subject=" + encodeURIComponent(betreff()) + "&body=" + encodeURIComponent(t.replace(/\n/g, "\r\n"));
    p.append(a);
    var r = el("div", "", "reihe"); r.append(kopierKnopf(t));
    erg.replaceChildren(el("h3", T.panneH), p, el("pre", t), r); zeige();
  }

  f.addEventListener("input", function (e) {
    var k = e.target.name; if (PRUEF[k] && !$("f-" + k).hidden && PRUEF[k]()) markiere(k, false);
  });

  f.addEventListener("submit", function (e) {
    e.preventDefault(); if (knopf.disabled) return;
    var falsch = Object.keys(PRUEF).filter(function (k) { var ok = PRUEF[k](); markiere(k, !ok); return !ok; });
    var platz = function (k) { return [].indexOf.call(f.elements, k === "was" ? f.querySelector('[name="was"]') : $(k)); };
    falsch.sort(function (a, b) { return platz(a) - platz(b); }); // auf der japanischen Seite steht der Nachname vorn
    fehl.hidden = !falsch.length; fehl.textContent = falsch.length ? T.fehlt : "";
    if (falsch.length) { (falsch[0] === "was" ? f.querySelector('[name="was"]') : $(falsch[0])).focus(); return; }
    erg.hidden = true;
    if (!ZIEL) { vorschau(); return; }
    var q = new URLSearchParams({ sprache: document.documentElement.lang, firma2: $("firma2").value, zeit: Date.now() - start, was: haken("was").join(","), wann: haken("wann").join(",") });
    TEXTE.forEach(function (k) { q.set(k, wert(k)); });
    var alt = knopf.textContent, ab = new AbortController(), uhr = setTimeout(function () { ab.abort(); }, 25000);
    knopf.disabled = true; knopf.textContent = T.sendet;
    // Wer per Autofill sehr schnell ist, wartet kurz, statt vom Spamschutz (4 Sekunden) abgelehnt zu werden
    var warte = Math.max(0, 4200 - (Date.now() - start));
    new Promise(function (r) { setTimeout(r, warte); }).then(function () { q.set("zeit", Date.now() - start); return fetch(ZIEL, { method: "POST", body: q, signal: ab.signal }); })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (!j.ok) throw new Error("abgelehnt"); danke(wert("vorname")); })
      .catch(panne)
      .then(function () { clearTimeout(uhr); knopf.disabled = false; knopf.textContent = alt; });
  });
})();
