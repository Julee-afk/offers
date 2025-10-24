# Markdown Konverter - Dokumentation

## Übersicht
Der Markdown Konverter ist eine modulare Erweiterung der VerumVita® Angebots-Generator-Anwendung. Er ermöglicht die Konvertierung von KI-generiertem Markdown-Text in professionell formatierte PDF- und Word-Dokumente mit VerumVita® Corporate Design.

## Features
- ✅ **Vollständiges Markdown-Parsing**: Unterstützt alle gängigen Markdown-Elemente
- ✅ **VerumVita® Design**: Konsistentes Corporate Design mit grünen Überschriften, Header und Footer
- ✅ **Live-Vorschau**: HTML-Rendering des Markdown-Textes in Echtzeit
- ✅ **Duale Ausgabe**: Gleichzeitige Generierung von PDF und Word
- ✅ **Modulare Architektur**: Unabhängig von der Angebots-Generator-Funktionalität
- ✅ **Beispiel-Markdown**: Integriertes Beispiel zum Testen

## Installation

### 1. Dependencies installieren
```bash
pip install -r requirements.txt
```

Die neue Dependency `markdown==3.5.1` wird für die Live-Vorschau benötigt.

### 2. Anwendung starten
```bash
streamlit run markdown_converter_app.py
```

Die Anwendung wird auf `http://localhost:8501` geöffnet.

## Verwendung

### 1. Markdown eingeben
Geben Sie Ihren Markdown-Text im linken Eingabefeld ein. Sie können auch auf "📋 Beispiel laden" klicken, um ein Beispiel-Dokument zu laden.

### 2. Live-Vorschau ansehen
Die rechte Spalte zeigt eine Live-Vorschau des formatierten Textes.

### 3. Dokumente erstellen
Klicken Sie auf "🚀 Dokumente erstellen", um PDF und Word zu generieren.

### 4. Downloads
Nach erfolgreicher Generierung erscheinen persistente Download-Buttons für beide Formate.

## Unterstützte Markdown-Elemente

### Überschriften
```markdown
# Überschrift 1
## Überschrift 2
### Überschrift 3
#### Überschrift 4
```

### Text-Formatierung
```markdown
**fetter Text**
*kursiver Text*
_kursiver Text_
***fett und kursiv***
~~durchgestrichen~~
`inline code`
```

### Listen
```markdown
# Ungeordnete Liste
- Punkt 1
- Punkt 2
  - Verschachtelter Punkt
  - Noch ein Punkt

# Geordnete Liste
1. Erster Schritt
2. Zweiter Schritt
3. Dritter Schritt
```

### Code-Blöcke
````markdown
```python
def hello():
    print("Hello World")
```
````

### Zitate
```markdown
> Dies ist ein Zitat
> mit mehreren Zeilen
```

### Tabellen
```markdown
| Spalte 1 | Spalte 2 | Spalte 3 |
|----------|----------|----------|
| Wert A   | Wert B   | Wert C   |
| Daten 1  | Daten 2  | Daten 3  |
```

### Links
```markdown
[Linktext](https://example.com)
```

### Horizontale Linien
```markdown
---
***
___
```

## Architektur

### Dateien
1. **`markdown_parser.py`**: Vollständiger Markdown-Parser
   - Klasse: `MarkdownParser`
   - Konvertiert Markdown in strukturierte `ParsedElement` Objekte

2. **`markdown_pdf_generator.py`**: PDF-Generator für Markdown
   - Klasse: `MarkdownPDFGenerator` (erbt von `PDFGenerator`)
   - Erstellt PDFs mit VerumVita® Design

3. **`markdown_docx_generator.py`**: Word-Generator für Markdown
   - Klasse: `MarkdownDocxGenerator` (erbt von `DocxGenerator`)
   - Erstellt Word-Dokumente mit VerumVita® Design

4. **`markdown_converter_app.py`**: Streamlit-Anwendung
   - Standalone UI für Markdown-Konvertierung
   - Live-Vorschau und persistente Downloads

### Design-Konsistenz
Beide Generatoren erben von den bestehenden `PDFGenerator` und `DocxGenerator` Klassen, um Design-Konsistenz zu gewährleisten:

- **Header**: Grüner Hintergrund mit VerumVita® Icons und Adresse
- **Footer**: Grüner Hintergrund mit Kontaktdaten und Seitenzahl
- **Farben**: VerumVita® Farbpalette (#43AE61, #45BA7F, #5D646C, etc.)
- **Schriftart**: Oswald (mit Helvetica als Fallback)
- **Überschriften**: Fett, Primär-Grün

## Beispiel-Code

### Python-API verwenden
```python
from markdown_pdf_generator import create_pdf_from_markdown
from markdown_docx_generator import create_docx_from_markdown

# Markdown-Text
markdown_text = """
# Mein Dokument
Dies ist ein **wichtiger** Text.

## Abschnitt
- Punkt 1
- Punkt 2
"""

# PDF erstellen
pdf_path = create_pdf_from_markdown(
    markdown_text=markdown_text,
    title="Mein Dokument",
    author="VerumVita Team"
)

# Word erstellen
docx_path = create_docx_from_markdown(
    markdown_text=markdown_text,
    title="Mein Dokument",
    author="VerumVita Team"
)
```

### Markdown-Parser direkt verwenden
```python
from markdown_parser import parse_markdown

markdown_text = "# Überschrift\nDies ist ein **Test**."
parsed_doc = parse_markdown(markdown_text)

# Zugriff auf Elemente
for element in parsed_doc.elements:
    print(f"Typ: {element.element_type}")
    print(f"Inhalt: {element.content}")
```

## Styling-Details

### PDF-Dokumente
- **Seitenformat**: A4
- **Ränder**: 
  - Oben: 4.5cm (für Header)
  - Unten: 3.5cm (für Footer)
  - Links/Rechts: 2cm
- **Überschriften**: 
  - H1: 24pt, Grün, Fett
  - H2: 16pt, Grün, Fett
  - H3: 13pt, Grün, Fett
- **Fließtext**: 11pt, Dunkelgrau
- **Code-Blöcke**: 9pt, Courier, grauer Hintergrund
- **Tabellen**: Grüner Header, grauer Hintergrund für Zeilen

### Word-Dokumente
- **Seitenformat**: A4
- **Ränder**: Wie PDF
- **Überschriften**: Gleiche Größen wie PDF, Grün
- **Listen**: Standard Word-Listenstile mit Einrückung
- **Code-Blöcke**: Courier New, grauer Hintergrund
- **Tabellen**: Grüner Header, grauer Hintergrund

## Fehlerbehandlung

### Ungültiger Markdown
Der Parser verarbeitet ungültigen oder unvollständigen Markdown gracefully:
- Nicht geschlossene Code-Blöcke werden automatisch geschlossen
- Unvollständige Tabellen werden als normale Absätze behandelt
- Fehlende Formatierungen werden ignoriert

### Fehlende Fonts
Falls Oswald nicht geladen werden kann, wird automatisch Helvetica als Fallback verwendet.

## Performance
- **Typische Dokumente** (2-5 Seiten): < 2 Sekunden
- **Große Dokumente** (10+ Seiten): < 5 Sekunden
- **Live-Vorschau**: Echtzeit-Rendering

## Unterschiede zur Angebots-Generator-Funktionalität

| Feature | Angebots-Generator | Markdown-Konverter |
|---------|-------------------|-------------------|
| **Eingabe** | Kundenanfrage + URLs | Reiner Markdown-Text |
| **KI-Integration** | Ja (Gemini) | Nein (manuell) |
| **Bildgenerierung** | Ja | Nein |
| **Markdown-Parsing** | Einfach | Vollständig |
| **Anwendungsfall** | Spezifische Angebote | Beliebige Dokumente |
| **Abhängigkeiten** | Web Scraper, Gemini | Keine |

## Best Practices

### 1. Struktur
- Beginnen Sie mit einer H1-Überschrift (wird als Dokumenttitel verwendet)
- Verwenden Sie H2-H3 für Abschnitte
- Nutzen Sie Listen für Aufzählungen

### 2. Formatierung
- Verwenden Sie **fett** für wichtige Begriffe
- Nutzen Sie *kursiv* für Betonungen
- Code-Blöcke mit Sprachangabe für Syntax-Highlighting

### 3. Tabellen
- Halten Sie Tabellen kompakt (max. 5-6 Spalten)
- Verwenden Sie aussagekräftige Header
- Kurze Zellentexte für bessere Lesbarkeit

### 4. Länge
- Empfohlen: 2-10 Seiten
- Lange Dokumente werden automatisch paginiert
- Footer zeigt aktuelle Seitenzahl

## Troubleshooting

### Problem: Keine Icons im Header
**Lösung**: Prüfen Sie, ob `public/icons.png` existiert. Falls nicht, wird automatisch ein Text-Fallback verwendet.

### Problem: Schriftart sieht anders aus
**Lösung**: Oswald konnte nicht geladen werden. Helvetica wird als Fallback verwendet. Dies ist normal und beeinträchtigt die Lesbarkeit nicht.

### Problem: Tabellen werden nicht korrekt dargestellt
**Lösung**: Prüfen Sie die Markdown-Syntax. Tabellen benötigen:
```markdown
| Kopf 1 | Kopf 2 |
|--------|--------|
| Wert 1 | Wert 2 |
```

### Problem: Code-Blöcke werden nicht erkannt
**Lösung**: Stellen Sie sicher, dass Sie drei Backticks verwenden:
````markdown
```python
code here
```
````

## Erweiterungsmöglichkeiten

### 1. Zusätzliche Markdown-Features
- Fußnoten
- Definitionslisten
- Task-Listen (- [ ] Todo)
- Emojis

### 2. Export-Formate
- HTML-Export
- LaTeX-Export
- Markdown mit inline-CSS

### 3. Design-Varianten
- Alternative Farbschemata
- Kunden-spezifische Designs
- Template-System

## Support
Bei Fragen oder Problemen:
- E-Mail: info@verumvita.de
- Website: www.verumvita.de

## Lizenz
© 2024 VerumVita®. Alle Rechte vorbehalten.
