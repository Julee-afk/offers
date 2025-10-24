# Changelog - VerumVita® Angebots-Generator

Alle wichtigen Änderungen an diesem Projekt werden in dieser Datei dokumentiert.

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
