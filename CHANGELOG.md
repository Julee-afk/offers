# Changelog - VerumVita® Angebots-Generator

Alle wichtigen Änderungen an diesem Projekt werden in dieser Datei dokumentiert.

## [2.3.0] - 2025-10-24

### ✨ Neue Features

#### Company-Customizer
- **Individuelle Firmendaten**: Benutzer können alle Firmendaten selbst anpassen
- **Vollständige Anpassung**: Firmenname, Adresse, Stadt, Telefon, E-Mail, Website
- **Echtzeit-Validierung**: E-Mail und Website werden automatisch validiert
- **Live-Vorschau**: Firmendaten werden in Vorschau angezeigt
- **Session-Persistenz**: Firmendaten bleiben während der Sitzung erhalten
- **Reset-Funktion**: Schnelles Zurücksetzen auf VerumVita®-Standard

#### Impressum
- **Separate Impressum-Seite**: Entwickler-Informationen und Projekt-Details
- **Open Source Hinweise**: MIT-Lizenz und Nutzungsbedingungen
- **Projekt-Links**: Backlinks zu verumvita.de und GitHub
- **Support-Informationen**: Kontaktdaten für Hilfe und Feedback
- **Technologie-Stack**: Übersicht über verwendete Technologien

#### Anpassbare Firmendaten
- Firmenname (z.B. "VerumVita®")
- Straße & Hausnummer (z.B. "Karmarschstr. 46")
- PLZ & Stadt (z.B. "30159 Hannover")
- Telefonnummer (z.B. "Tel: +49 (0) 511 874 59 101")
- E-Mail-Adresse (mit Validierung)
- Website (mit Validierung)

### 🔧 Technische Ergänzungen

#### Neue Dateien
- **`company_config.py`**: Zentrale Firmendaten-Konfigurationsklasse
  - `CompanyConfig`: Dataclass für alle Firmendaten
  - `CompanyTemplates`: Vordefinierte Firmen-Templates
  - E-Mail-Validierung
  - Website-Validierung
  
- **`company_customizer_ui.py`**: Streamlit UI-Komponente
  - `render_company_customizer()`: Hauptfunktion für UI-Rendering
  - `get_current_company_config()`: Holt aktuelle Config aus Session State
  - `reset_company_to_default()`: Reset-Funktion
  - `initialize_company_state()`: Initialisiert Session State

- **`pages/Impressum.py`**: Impressum-Seite
  - Entwickler-Informationen (Julian Jaschinger)
  - Projekt-Beschreibung (Open Source)
  - Links zu Hauptprojekten (verumvita.de, GitHub)
  - Lizenz-Informationen (MIT)
  - Support & Kontakt
  - Disclaimer

#### Angepasste Module

**pdf_generator.py**:
- `__init__` akzeptiert `CompanyConfig` Parameter (optional)
- Dynamische Firmendaten aus Config statt Hard-Coded Constants
- Firmendaten in Header und Footer aus Config
- Rückwärtskompatibel (Default = VerumVita®-Daten)

**docx_generator.py**:
- Analog zu `pdf_generator.py`
- `__init__` mit `CompanyConfig` Parameter
- Firmendaten in Header und Footer aus Config

**markdown_pdf_generator.py**:
- `MarkdownPDFGenerator.__init__` mit `company_config` Parameter
- `create_pdf_from_markdown()` mit `company_config` Parameter

**markdown_docx_generator.py**:
- `MarkdownDocxGenerator.__init__` mit `company_config` Parameter
- `create_docx_from_markdown()` mit `company_config` Parameter

**main_app.py**:
- Import von `company_customizer_ui`
- `render_company_customizer()` in Sidebar integriert
- `get_current_company_config()` an Generatoren übergeben
- Impressum-Button in Navigation

### 📚 Neue Dokumentation

- **`COMPANY_CUSTOMIZER_REQUIREMENTS.md`**: Vollständige Requirements
- **`COMPANY_CUSTOMIZER_GUIDE.md`**: Benutzer-Anleitung
- README.md aktualisiert mit Open Source Hinweisen

### 🎯 Verbesserungen

- **Open Source Ready**: App kann nun von anderen Firmen genutzt werden
- **Zentrale Konfiguration**: DRY-Prinzip durch zentrale Config-Klassen
- **Rückwärtskompatibilität**: Alte Funktionen bleiben vollständig erhalten
- **Validierung**: Verhindert ungültige E-Mail und Website-Eingaben
- **Konsistenz**: Identische Firmendaten in PDF und Word

### 🐛 Bugfixes

- Keine - Neue Features ohne Breaking Changes

### 🔒 Sicherheit

- Keine Sicherheitsupdates in dieser Version

---

## [2.2.0] - 2025-10-24

### ✨ Neue Features

#### Farb-Customizer
- **Individuelle Farbanpassung**: Benutzer können alle Dokumentfarben selbst anpassen
- **Vordefinierte Farbschemata**: 4 professionelle Farbschemata zur Auswahl
  - VerumVita (Standard)
  - Professionelles Blau
  - Elegantes Lila
  - Modernes Orange
- **Live-Vorschau**: Farbänderungen werden in Echtzeit visualisiert
- **Hex-Code & Color Picker**: Duale Eingabemethoden für maximale Flexibilität
- **Session-Persistenz**: Farben bleiben während der Sitzung erhalten
- **Reset-Funktion**: Schnelles Zurücksetzen auf VerumVita-Standard

#### Anpassbare Elemente
- Header-Hintergrund
- Footer-Hintergrund
- Überschrift 1, 2, 3 (H1, H2, H3)
- Haupttext
- Betonter Text
- Kleintext / Metadaten
- Button-Farbe (Normal & Hover)

### 🔧 Technische Ergänzungen

#### Neue Dateien
- **`color_config.py`**: Zentrale Farb-Konfigurationsklasse
  - `ColorConfig`: Dataclass für alle Farbwerte
  - `ColorSchemes`: Vordefinierte Farbschemata
  - Hex-zu-RGB-Konvertierung für Word-Dokumente
  - Validierung von Hex-Farbcodes
  
- **`color_customizer_ui.py`**: Streamlit UI-Komponente
  - `render_color_customizer()`: Hauptfunktion für UI-Rendering
  - `get_current_color_config()`: Holt aktuelle Config aus Session State
  - `reset_colors_to_default()`: Reset-Funktion
  - `update_button_colors()`: Dynamische CSS-Aktualisierung

#### Angepasste Module

**pdf_generator.py**:
- `__init__` akzeptiert `ColorConfig` Parameter (optional)
- Dynamische Farben aus Config statt Hard-Coded Constants
- Rückwärtskompatibel (Default = VerumVita-Farben)

**docx_generator.py**:
- Analog zu pdf_generator.py
- Automatische RGB-Konversion aus Hex

**markdown_pdf_generator.py**:
- `create_pdf_from_markdown()` akzeptiert `color_config` Parameter
- ColorConfig wird an Parent-Klasse übergeben

**markdown_docx_generator.py**:
- `create_docx_from_markdown()` akzeptiert `color_config` Parameter
- ColorConfig wird an Parent-Klasse übergeben

**main_app.py**:
- Integration des Farb-Customizers in Sidebar
- Automatische Übergabe der ColorConfig an Generatoren
- Dynamische Button-Farben basierend auf Auswahl

### 📚 Dokumentation

- **`COLOR_CUSTOMIZER_GUIDE.md`**: Umfassende Benutzeranleitung
  - Schritt-für-Schritt-Anleitungen
  - Farb-Tipps und Best Practices
  - Beispiele und Fehlerb ehebung
  
- **`COLOR_CUSTOMIZER_REQUIREMENTS.md`**: Technische Spezifikation
  - Funktionale & Nicht-funktionale Anforderungen
  - Architektur-Diagramme
  - Test-Szenarien
  - Implementierungsplan

- **README.md**: Update mit Farb-Customizer-Feature

### 🎯 Vorteile des Farb-Customizers

1. **Flexibilität**: Dokumente an Kunden-CI/CD anpassen
2. **Professionalität**: Konsistente Farben in PDF und Word
3. **Zeitersparnis**: Vordefinierte Schemata für schnelle Anpassung
4. **Benutzerfreundlichkeit**: Intuitive UI mit Live-Vorschau
5. **Kreativität**: Unbegrenzte Farbkombinationen möglich

### 💡 Verwendung

**Schnellstart**:
1. Navigieren Sie zu Angebots-Generator oder Markdown-Konverter
2. Öffnen Sie "🎨 Farb-Anpassungen" in der Sidebar
3. Wählen Sie ein vordefiniertes Schema ODER passen Sie Farben einzeln an
4. Prüfen Sie die Vorschau
5. Erstellen Sie Ihr Dokument mit den neuen Farben

**Beispiel - Kundenspezifische Farben**:
```
Kunde hat Blau (#0066CC) als Firmenfarbe
→ Alle Überschriften auf #0066CC setzen
→ Header/Footer auf #0066CC setzen
→ Dokument erstellen
→ Perfekt abgestimmt auf Kunden-Branding!
```

---

## [2.1.0] - 2025-10-23

### ✨ Neue Features

#### Word-Export (.docx)
- **Multi-Format-Download**: Angebotsbeschreibungen können jetzt sowohl als PDF als auch als Word-Dokument heruntergeladen werden
- **Vollständig editierbar**: Word-Format ermöglicht flexible Nachbearbeitung und individuelle Anpassungen
- **Identisches Design**: Beide Formate nutzen das VerumVita® Corporate Design mit gleicher Formatierung
- **Markdown-Support**: Vollständige Konvertierung der Markdown-Formatierung in Word-Formatierung
- **Professionelles Layout**: Header, Footer und Seitenformatierung im VerumVita®-Stil

### 🔧 Technische Ergänzungen

#### Neue Datei: docx_generator.py
- Neues Modul `DocxGenerator` für Word-Dokument-Generierung
- Verwendung der `python-docx` Bibliothek (v1.1.0)
- Features:
  - Automatisches Header/Footer-Layout mit VerumVita®-Design
  - Markdown-Parsing für Word-Formatierung (`**fett**`, `*kursiv*`, etc.)
  - VerumVita®-Farbschema in RGB-Farben
  - Automatische Seitennummerierung
  - Professionelle Absatzformatierung
  - Unterstützung für Titelbilder

#### app.py - Erweitert
- Integration des `DocxGenerator`
- Parallele Generierung von PDF und Word-Dokumenten
- Zwei Download-Buttons nebeneinander (PDF & Word)
- Automatische Dateinamen für beide Formate
- Cleanup für beide temporären Dateien

#### requirements.txt
- Neue Abhängigkeit: `python-docx==1.1.0`

### 📚 Dokumentation

- README.md mit Word-Export-Feature aktualisiert
- Projektstruktur um `docx_generator.py` ergänzt
- Technologie-Stack um `python-docx` erweitert
- Funktionsweise-Beschreibung für beide Formate

### 🎯 Vorteile des Word-Exports

1. **Flexibilität**: Individuelle Nachbearbeitung vor dem Versand möglich
2. **Kompatibilität**: Word-Dokumente lassen sich einfach in andere Systeme integrieren
3. **Teamarbeit**: Mehrere Personen können das Dokument überarbeiten
4. **Versionierung**: Änderungen können nachverfolgt werden
5. **Professionalität**: Kunde hat die Wahl zwischen festem PDF und editierbarem Word

### 💡 Verwendung

Nach der Generierung stehen beide Download-Buttons zur Verfügung:
- **PDF**: Ideal für finalen Versand, Archivierung und Präsentation
- **Word**: Ideal für Anpassungen, Kommentare und interne Abstimmungen

---

## [2.0.0] - 2025-10-23

### ✨ Neue Features

#### 1. Angebotsbeschreibung statt vollständigem Angebot
- **Kompakte Darstellung**: Anstatt vollständiger Angebote werden nun präzise Beschreibungen erstellt (max. 1-2 DIN A4 Seiten)
- **Fokus auf Möglichkeiten**: Beschreibung der Kernkompetenzen und Lösungsansätze
- **Preisspannen**: Grobe Investitionsrahmen statt detaillierter Preistabellen
- **Call-to-Action**: Einladung zum persönlichen Gespräch für Detailklärung
- **Professioneller Erstkontakt**: Ideale Basis für weiterführende Gespräche

#### 2. Markdown-Formatierung für bessere Strukturierung
Inspiriert von [llm-markdown](https://github.com/skovy/llm-markdown):
- **Überschriften-Support**: `#` und `##` für hierarchische Struktur
- **Text-Hervorhebung**: `**fett**` für wichtige Begriffe
- **Betonung**: `*kursiv*` und `_unterstrichen_` für Emphase
- **Automatische Konvertierung**: Markdown wird nahtlos in PDF-Formatierung umgewandelt
- **Bessere Lesbarkeit**: Strukturierte, professionelle PDFs

### 🔧 Technische Verbesserungen

#### gemini_service.py
- Neuer Prompt für Angebotsbeschreibungen (kompakter, max. 1-2 Seiten)
- Markdown-Formatierung in JSON-Ausgabe
- Angepasste Datenstruktur:
  - `introduction` → Markdown-formatierte Einleitung
  - `capabilities` → Kernkompetenzen (statt `services`)
  - `approach` → Lösungsansatz
  - `scope_estimate` → Grobe Einordnung (statt `timeline`)
  - `investment_range` → Preisspanne (statt `pricing` Tabelle)
  - `call_to_action` → Einladung zum Gespräch (statt `next_steps`)

#### pdf_generator.py
- Neue Markdown-Parsing-Funktion `_parse_markdown()`
- Unterstützung für Markdown-Syntax:
  - `#` → Überschrift 1
  - `##` → Überschrift 2
  - `**text**` → Fettschrift
  - `*text*` → Kursiv
  - `_text_` → Kursiv/Betont
- Neue Styling-Optionen:
  - `CustomHeading3` für detailliertere Strukturierung
  - `CustomBullet` für Aufzählungen
  - `CustomEmphasis` für betonten Text
- Vereinfachte PDF-Generierung (keine komplexen Tabellen mehr)
- Kompakteres Layout für 1-2 Seiten

#### app.py
- Aktualisierte Benutzeroberfläche
- Neue Info-Box mit Hinweis auf Angebotsbeschreibungen
- Angepasste Download-Dateinamen (`Angebotsbeschreibung_VerumVita_...`)
- Aktualisierte Erfolgsmeldungen

### 📚 Dokumentation

- README.md aktualisiert mit neuen Features
- CHANGELOG.md erstellt
- .env.example Datei hinzugefügt
- Inline-Kommentare verbessert

### 🎯 Vorteile der neuen Version

1. **Professioneller Erstkontakt**: Kompakte Beschreibung statt überwältigendem Angebot
2. **Zeitersparnis**: Schnellere Erstellung durch Fokus auf das Wesentliche
3. **Bessere Lesbarkeit**: Markdown-Strukturierung macht PDFs übersichtlicher
4. **Flexibilität**: Preisspannen erlauben Anpassung im Gespräch
5. **Gesprächsanlass**: Einladung zum persönlichen Termin als Abschluss

### ⚠️ Breaking Changes

- Altes Angebots-Format wird nicht mehr unterstützt
- JSON-Struktur der Gemini-Ausgabe hat sich geändert
- Alte PDF-Templates sind nicht kompatibel

### 🔄 Migration

Für bestehende Nutzer:
1. Keine Änderungen an der `.env` Datei notwendig
2. Alte PDFs bleiben erhalten
3. Neue Angebotsbeschreibungen werden im neuen Format erstellt
4. Bei Bedarf kann das alte Format über Git-History wiederhergestellt werden

---

## [1.0.0] - Initial Release

### Features
- KI-gestützte Angebotserstellung mit Google Gemini
- Web-Scraping für Kundenanalyse
- Bildgenerierung mit Gemini Imagen
- PDF-Generierung im VerumVita® Corporate Design
- Streamlit-basierte Benutzeroberfläche
