# join.craftkai.com

Seite für Handwerk und Kunst zu den Craftkai-Events 2027, Deutsch und Englisch, mit Formular an support@craftkai.com.

| Pfad | Inhalt |
|---|---|
| `quelle/bauen.py` | alle Texte und Datenschutzhinweise, baut die Seiten |
| `docs/` | fertige Seite für GitHub Pages, dazu `stil.css` und `formular.js` |
| `skript/Code.gs` | Google Apps Script, schickt das Formular als E-Mail. Betreff steht oben in `BETREFF` |
| `test/` | `python3 test/test.py` prüft Formular, Mail, Fehlerfälle, Breiten und Links |

## Ändern

Texte in `quelle/bauen.py` ändern, dann mit der Adresse der Web-App bauen (steht als `data-ziel` in `docs/index.html`):

```
python3 quelle/bauen.py --ziel <Adresse der Web-App>
python3 test/test.py
```

GitHub Pages veröffentlicht `docs/` nach jedem Push auf `main`. Das Mailskript liegt als „Craftkai Join Formular“ im Google-Workspace-Konto (igamilab.com). Nach einer Änderung an `skript/Code.gs` dort unter Bereitstellen > Bereitstellungen verwalten eine neue Version der bestehenden Bereitstellung anlegen, damit die Adresse gleich bleibt.

Domain: bei INWX für craftkai.com `join` CNAME `engelbartjp.github.io`.
