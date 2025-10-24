# Markdown-zu-PDF/Word Konverter - Requirements

## Projektübersicht
Modulare Funktionalität zur Konvertierung von KI-generiertem Markdown-Text in strukturierte PDF- und Word-Dokumente mit VerumVita® Corporate Design.

## Ziele
1. **Modulare Implementierung**: Unabhängig von der bestehenden Angebots-Generator-Funktionalität
2. **Markdown-Parsing**: Vollständige Unterstützung für gängige Markdown-Syntax
3. **Design-Konsistenz**: Nutzung des bestehenden VerumVita® Corporate Designs
4. **Flexibilität**: Eingabe von beliebigem Markdown-Text (KI-Output)
5. **Duale Ausgabe**: Gleichzeitige Generierung von PDF und Word-Dokumenten

## Funktionale Anforderungen

### 1. Markdown-Parsing (inspiriert von llm-markdown)
#### Unterstützte Markdown-Elemente:
- **Überschriften**: `#`, `##`, `###`, `####` (H1-H4)
- **Text-Formatierung**:
  - `**fett**` → Fettschrift
  - `*kursiv*` oder `_kursiv_` → Kursivschrift
  - `***fett-kursiv***` → Fett + Kursiv
  - `~~durchgestrichen~~` → Durchgestrichen
- **Listen**:
  - Ungeordnete Listen: `- Item`, `* Item`, `+ Item`
  - Geordnete Listen: `1. Item`, `2. Item`
  - Verschachtelte Listen (bis 3 Ebenen)
- **Code**:
  - Inline-Code: `` `code` ``
  - Code-Blöcke: ` ```language\ncode\n``` `
- **Zitate**: `> Zitat`
- **Horizontale Linien**: `---`, `***`, `___`
- **Links**: `[Text](URL)`
- **Tabellen**: Markdown-Tabellen-Syntax
- **Absätze**: Automatische Erkennung durch Leerzeilen

### 2. Design-Spezifikationen (VerumVita® Corporate Design)
#### Farben (wie in bestehenden Generatoren):
- **Primär-Grün**: `#43AE61`
- **Sekundär-Grün**: `#45BA7F`
- **Primär-Grau**: `#5D646C`
- **Sekundär-Grau**: `#939BA0`
- **Akzent-Lila**: `#9203B6`
- **Weiß**: `#FFFFFF`

#### Typografie:
- **Schriftart**: Oswald (mit Helvetica als Fallback)
- **Überschriften**: Fett, Primär-Grün
  - H1: 24pt
  - H2: 16pt
  - H3: 13pt
  - H4: 11pt
- **Fließtext**: 11pt, Primär-Grau
- **Code**: Monospace (Courier), 10pt

#### Layout:
- **Header**: Grüner Hintergrund mit VerumVita® Icons und Adresse (wie bestehend)
- **Footer**: Grüner Hintergrund mit Kontaktdaten und Seitenzahl (wie bestehend)
- **Seitenränder**: 
  - Oben: 4.5cm (für Header)
  - Unten: 3.5cm (für Footer)
  - Links/Rechts: 2cm
- **Seitenformat**: A4

### 3. Architektur

#### Neue Dateien:
1. **`markdown_parser.py`**
   - Klasse: `MarkdownParser`
   - Methoden:
     - `parse(markdown_text: str) -> ParsedDocument`
     - `_parse_headings(line: str) -> tuple`
     - `_parse_inline_formatting(text: str) -> list`
     - `_parse_lists(lines: list) -> list`
     - `_parse_code_blocks(lines: list) -> list`
     - `_parse_tables(lines: list) -> list`

2. **`markdown_pdf_generator.py`**
   - Klasse: `MarkdownPDFGenerator`
   - Erbt Design-Elemente von `PDFGenerator`
   - Methoden:
     - `create_markdown_pdf(markdown_text: str, title: str = None) -> str`
     - `_add_parsed_element(story, element, element_type)`
     - Wiederverwendung von `_draw_header()` und `_draw_footer()` aus `PDFGenerator`

3. **`markdown_docx_generator.py`**
   - Klasse: `MarkdownDocxGenerator`
   - Erbt Design-Elemente von `DocxGenerator`
   - Methoden:
     - `create_markdown_docx(markdown_text: str, title: str = None) -> str`
     - `_add_parsed_element(doc, element, element_type)`
     - Wiederverwendung von `_add_header()` und `_add_footer()` aus `DocxGenerator`

4. **`markdown_converter_app.py`**
   - Streamlit-Anwendung für die Markdown-Konvertierung
   - Unabhängige UI mit eigenem Routing
   - Features:
     - Textarea für Markdown-Eingabe (mit Vorschau)
     - Live-Markdown-Preview
     - Download-Buttons für PDF und Word
     - Beispiel-Markdown zum Testen

#### Integration in bestehende Struktur:
- **Modularer Ansatz**: Keine Änderungen an bestehenden Dateien
- **Code-Wiederverwendung**: Shared Design-Komponenten durch Vererbung
- **Separate App**: `markdown_converter_app.py` kann unabhängig gestartet werden

### 4. Benutzeroberfläche (Streamlit)

#### Layout:
```
┌─────────────────────────────────────────────┐
│  VerumVita® Markdown Konverter              │
├─────────────────────────────────────────────┤
│  [Markdown-Eingabe]         [Live-Vorschau] │
│  (Textarea, links)          (Rechts)        │
│                                             │
│  [Beispiel laden]  [Vorschau aktualisieren] │
│                                             │
│  [PDF Download]    [Word Download]          │
└─────────────────────────────────────────────┘
```

#### Features:
1. **Markdown-Eingabe**: Großes Textarea-Feld (links)
2. **Live-Vorschau**: HTML-Rendering des Markdowns (rechts)
3. **Beispiel-Button**: Lädt Beispiel-Markdown zum Testen
4. **Konvertieren-Button**: Generiert PDF und Word
5. **Download-Buttons**: Persistente Downloads (wie in bestehender App)
6. **Optionaler Titel**: Eingabefeld für Dokumententitel

### 5. Technische Details

#### Dependencies:
- **Neu**: `markdown` (für Markdown-zu-HTML-Konvertierung in Vorschau)
- **Bestehend**: `reportlab`, `python-docx`, `streamlit`

#### Markdown-Parsing-Strategie:
1. **Zeilenweise Verarbeitung**: Iteriere durch Zeilen
2. **State-Machine**: Tracking von Listen, Code-Blöcken, Tabellen
3. **Inline-Parsing**: Regex für inline-Formatierungen
4. **Element-Baum**: Erstelle strukturierte Repräsentation

#### Code-Beispiel für Parser:
```python
class ParsedElement:
    def __init__(self, element_type, content, level=None, style=None):
        self.type = element_type  # 'heading', 'paragraph', 'list', etc.
        self.content = content
        self.level = level        # For headings, list nesting
        self.style = style        # bold, italic, code, etc.

class ParsedDocument:
    def __init__(self):
        self.elements = []
        self.title = None
```

### 6. Testing

#### Test-Markdown:
```markdown
# Hauptüberschrift
Dies ist ein **wichtiger** Text mit *Betonung*.

## Unterüberschrift
- Listenpunkt 1
- Listenpunkt 2
  - Verschachtelter Punkt

### Code-Beispiel
```python
def hello():
    print("Hello World")
```

> Dies ist ein Zitat

---

**Tabelle:**
| Spalte 1 | Spalte 2 |
|----------|----------|
| Wert 1   | Wert 2   |
```

### 7. Qualitätskriterien
- ✅ Modulare Implementierung (keine Breaking Changes)
- ✅ Design-Konsistenz mit bestehenden Dokumenten
- ✅ Vollständiges Markdown-Parsing (alle gängigen Elemente)
- ✅ Fehlerbehandlung bei ungültigem Markdown
- ✅ Performance: < 3 Sekunden für typische Dokumente
- ✅ Benutzerfreundliche UI mit Vorschau

## Nicht-funktionale Anforderungen
1. **Code-Qualität**: PEP 8 konform, Type Hints
2. **Dokumentation**: Docstrings für alle Klassen und Methoden
3. **Fehlerbehandlung**: Graceful degradation bei Parsing-Fehlern
4. **Logging**: Info-Level für erfolgreiche Konvertierungen, Warning für Fehler

## Auslieferung
1. Vier neue Python-Dateien (siehe Architektur)
2. Update `requirements.txt` (markdown-Library)
3. Dokumentation in `MARKDOWN_CONVERTER.md`
4. Test-Beispiele in `markdown_examples/`

## Zeitrahmen
- **Entwicklung**: ~4-6 Stunden
- **Testing**: ~1-2 Stunden
- **Dokumentation**: ~1 Stunde

## Erfolgs-Metriken
- ✅ Alle gängigen Markdown-Elemente werden korrekt konvertiert
- ✅ PDF und Word behalten VerumVita® Design bei
- ✅ UI ist intuitiv bedienbar
- ✅ Keine Abhängigkeiten zur bestehenden Angebots-Generator-Funktionalität
