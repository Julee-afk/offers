# Markdown Konverter - Quick Start Guide

## Sofort starten

### 1. Markdown-Konverter starten
```bash
# Im Projektverzeichnis (mit aktiviertem venv)
streamlit run markdown_converter_app.py
```

Die App öffnet sich automatisch unter `http://localhost:8501`

### 2. Schnelltest mit Beispiel
1. Klicken Sie auf "📋 Beispiel laden" in der Sidebar
2. Sehen Sie sich die Live-Vorschau rechts an
3. Klicken Sie auf "🚀 Dokumente erstellen"
4. Laden Sie PDF und Word herunter

## Hauptanwendung vs. Markdown-Konverter

### Angebots-Generator (Haupt-App)
```bash
streamlit run app.py
```
- **Zweck**: KI-gestützte Angebotserstellung
- **Eingabe**: Kundenanfrage + Website-URLs
- **Features**: Web-Scraping, KI-Generierung, Bildgenerierung
- **Ausgabe**: Professionelle Angebotsdokumente

### Markdown-Konverter (Neue Funktionalität)
```bash
streamlit run markdown_converter_app.py
```
- **Zweck**: Markdown-zu-PDF/Word-Konvertierung
- **Eingabe**: Reiner Markdown-Text
- **Features**: Live-Vorschau, vollständiges Markdown-Parsing
- **Ausgabe**: Strukturierte Dokumente im VerumVita® Design

## Typische Anwendungsfälle

### Use Case 1: KI-Output konvertieren
Sie haben Text von ChatGPT, Claude oder Gemini in Markdown:
1. Kopieren Sie den Text
2. Fügen Sie ihn in den Markdown-Konverter ein
3. Erstellen Sie professionelle Dokumente

### Use Case 2: Dokumentation erstellen
Schreiben Sie technische Dokumentation in Markdown:
```markdown
# API Dokumentation

## Endpoints

### GET /api/users
Gibt eine Liste aller Benutzer zurück.

**Parameter:**
- `page`: Seitennummer (optional)
- `limit`: Anzahl pro Seite (optional)

**Beispiel:**
```
GET /api/users?page=1&limit=10
```
```

### Use Case 3: Meeting-Notes formatieren
Konvertieren Sie Meeting-Notizen in professionelle Protokolle:
```markdown
# Team Meeting - 24.10.2024

## Teilnehmer
- Max Mustermann
- Maria Müller
- John Doe

## Agenda
1. Projektstand
2. Nächste Schritte
3. Offene Punkte

## Beschlüsse
- **Budget erhöhen** um 10%
- *Deadline verschieben* auf 31.12.2024
```

## Praktische Beispiele

### 1. Laden Sie ein Beispiel
```bash
# Beispiel 1: Einfaches Dokument
cat markdown_examples/beispiel_1_einfach.md

# Beispiel 2: Projektbericht
cat markdown_examples/beispiel_2_projektbericht.md
```

### 2. Testen Sie verschiedene Markdown-Elemente
Probieren Sie in der App:
- Überschriften verschiedener Ebenen
- Listen (verschachtelt)
- Code-Blöcke mit Syntax
- Tabellen
- Zitate

## API-Nutzung (Python)

### PDF erstellen
```python
from markdown_pdf_generator import create_pdf_from_markdown

markdown_text = """
# Mein Dokument
Dies ist ein **Test**.
"""

pdf_path = create_pdf_from_markdown(
    markdown_text=markdown_text,
    title="Mein Dokument",
    author="Max Mustermann"
)

print(f"PDF erstellt: {pdf_path}")
```

### Word erstellen
```python
from markdown_docx_generator import create_docx_from_markdown

docx_path = create_docx_from_markdown(
    markdown_text=markdown_text,
    title="Mein Dokument",
    author="Max Mustermann"
)

print(f"Word erstellt: {docx_path}")
```

### Beide gleichzeitig
```python
from markdown_pdf_generator import create_pdf_from_markdown
from markdown_docx_generator import create_docx_from_markdown

markdown_text = open('mein_dokument.md').read()

# PDF
pdf_path = create_pdf_from_markdown(markdown_text, title="Report")

# Word
docx_path = create_docx_from_markdown(markdown_text, title="Report")

print("Dokumente erstellt!")
```

## Markdown-Cheatsheet

### Überschriften
```markdown
# H1 - Hauptüberschrift
## H2 - Unterüberschrift
### H3 - Abschnittsüberschrift
#### H4 - Unterabschnitt
```

### Text-Formatierung
```markdown
**Fett**
*Kursiv*
***Fett und Kursiv***
~~Durchgestrichen~~
`Inline Code`
```

### Listen
```markdown
# Ungeordnet
- Punkt 1
- Punkt 2
  - Unterpunkt

# Geordnet
1. Schritt 1
2. Schritt 2
3. Schritt 3
```

### Code
````markdown
Inline: `code`

Block:
```python
def hello():
    print("Hello")
```
````

### Tabellen
```markdown
| Spalte 1 | Spalte 2 |
|----------|----------|
| Wert 1   | Wert 2   |
```

### Zitate
```markdown
> Dies ist ein Zitat
> über mehrere Zeilen
```

### Links
```markdown
[Linktext](https://example.com)
```

### Horizontale Linie
```markdown
---
```

## Tipps & Tricks

### 1. Live-Vorschau nutzen
Die Live-Vorschau zeigt in Echtzeit, wie Ihr Dokument aussehen wird. Nutzen Sie diese, um Formatierungsfehler zu erkennen.

### 2. Beispiele als Vorlage
Laden Sie ein Beispiel und passen Sie es an Ihre Bedürfnisse an.

### 3. Dokumententitel
Lassen Sie das Titel-Feld leer, um die erste H1-Überschrift als Titel zu verwenden.

### 4. Code-Blöcke mit Sprache
Geben Sie immer eine Sprache an für bessere Formatierung:
````markdown
```python
# Python-Code
```

```javascript
// JavaScript-Code
```
````

### 5. Tabellen kompakt halten
Für bessere Lesbarkeit:
- Max. 5-6 Spalten
- Kurze Zellentexte
- Aussagekräftige Header

## Fehlerbehebung

### Problem: Icons fehlen im Header
**Lösung**: Stellen Sie sicher, dass `public/icons.png` existiert. Der Fallback-Text wird automatisch verwendet.

### Problem: Vorschau wird nicht aktualisiert
**Lösung**: Klicken Sie in das Eingabefeld oder ändern Sie den Text.

### Problem: Code-Block nicht formatiert
**Lösung**: Verwenden Sie drei Backticks:
````markdown
```
code here
```
````

### Problem: Tabelle wird nicht erkannt
**Lösung**: Stellen Sie sicher, dass die Trennzeile korrekt ist:
```markdown
| Header |
|--------|
| Wert   |
```

## Integration in Workflows

### Workflow 1: KI → Markdown → Dokument
1. Generieren Sie Content mit KI (ChatGPT, etc.)
2. Lassen Sie Markdown-Output generieren
3. Kopieren Sie in Markdown-Konverter
4. Erstellen Sie Dokumente

### Workflow 2: Markdown-Datei → Dokument
1. Schreiben Sie Markdown in Ihrem Editor
2. Kopieren Sie den Inhalt
3. Fügen Sie in Konverter ein
4. Exportieren Sie als PDF/Word

### Workflow 3: Batch-Verarbeitung (Python)
```python
import os
from markdown_pdf_generator import create_pdf_from_markdown

# Verarbeite alle .md Dateien
for filename in os.listdir('markdown_files'):
    if filename.endswith('.md'):
        with open(f'markdown_files/{filename}') as f:
            markdown_text = f.read()
        
        pdf_path = create_pdf_from_markdown(
            markdown_text,
            title=filename.replace('.md', '')
        )
        print(f"Erstellt: {pdf_path}")
```

## Nächste Schritte

### Erkunden Sie die Beispiele
```bash
# Sehen Sie sich die Beispiele an
ls markdown_examples/

# Öffnen Sie ein Beispiel
cat markdown_examples/beispiel_2_projektbericht.md
```

### Testen Sie die API
Erstellen Sie ein Python-Skript für eigene Automatisierungen.

### Lesen Sie die vollständige Dokumentation
```bash
cat MARKDOWN_CONVERTER.md
```

## Support
Bei Fragen:
- 📧 E-Mail: info@verumvita.de
- 🌐 Website: www.verumvita.de
- 📖 Dokumentation: `MARKDOWN_CONVERTER.md`

---

**Viel Erfolg mit dem Markdown-Konverter!** 🚀
