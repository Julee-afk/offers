# VerumVita® Angebots-Generator 📄

Eine intelligente Webanwendung zur automatischen Erstellung professioneller **Angebotsbeschreibungen** für VerumVita® mit KI-Unterstützung.

## 🌟 Features

- **KI-gestützte Angebotserstellung**: Nutzt Google Gemini AI zur Analyse von Kundenanfragen und Erstellung maßgeschneiderter Angebotsbeschreibungen
- **Kompakte Beschreibungen**: Erstellt präzise Angebotsbeschreibungen (1-2 DIN A4 Seiten) statt vollständiger Angebote
- **Markdown-Formatierung**: Nutzt Markdown für bessere Strukturierung und Lesbarkeit der Dokumente
- **Web-Scraping**: Automatische Analyse der Websites von Auftraggeber und Auftragnehmer
- **Bildgenerierung**: Erstellt professionelle Titelbilder mit Gemini Imagen
- **Multi-Format-Export**: Dokumente als PDF und Word (.docx) herunterladen
- **PDF-Generierung**: Hochwertige PDF-Dokumente im VerumVita® Corporate Design
- **Word-Export**: Vollständig editierbare Word-Dokumente für flexible Nachbearbeitung
- **🎨 Farb-Customizer**: Passen Sie alle Dokumentfarben individuell an Ihre Bedürfnisse an
- **Benutzerfreundliches Interface**: Intuitive Streamlit-Oberfläche

## 📝 Was ist eine Angebotsbeschreibung?

Die Anwendung erstellt **keine vollständigen Angebote**, sondern **präzise Beschreibungen** (max. 1-2 Seiten) dessen, was VerumVita® liefern kann:

- ✅ Kompakte Darstellung der Kernkompetenzen
- ✅ Grober Lösungsansatz
- ✅ Einordnung des Projektumfangs
- ✅ Preisspanne statt detaillierter Aufstellung
- ✅ Einladung zum persönlichen Gespräch für Details

Dies ermöglicht eine erste professionelle Kontaktaufnahme, die dann in einem persönlichen Gespräch vertieft wird.

## 🎨 VerumVita® Design & Farb-Customizer

Die Anwendung verwendet standardmäßig das offizielle VerumVita® Corporate Design:
- **Primärfarbe Grün**: `#43AE61`
- **Sekundärfarbe Grün**: `#45BA7F`
- **Primärfarbe Grau**: `#5D646C`
- **Sekundärfarbe Grau**: `#939BA0`
- **Akzentfarbe Lila**: `#9203B6`

**NEU: Farb-Customizer** 🎨
- Passen Sie alle Dokumentfarben individuell an
- 4 vordefinierte Farbschemata (VerumVita, Blau, Lila, Orange)
- Live-Vorschau Ihrer Farbauswahl
- Hex-Code und Color Picker Eingabe
- Ideal für kundenspezifisches Branding

Siehe [COLOR_CUSTOMIZER_GUIDE.md](COLOR_CUSTOMIZER_GUIDE.md) für Details.

**Firmendaten**: Karmarschstr. 46, 30159 Hannover

## 📋 Voraussetzungen

- Python 3.8 oder höher
- Google Gemini API Key ([hier erhalten](https://aistudio.google.com/apikey))

## 🚀 Installation

### 1. Repository klonen

```bash
git clone https://github.com/Julee-afk/offers.git
cd offers
```

Alternativ können Sie das Repository auch als ZIP-Datei herunterladen und entpacken.

### 2. Virtuelle Umgebung erstellen (empfohlen)

```bash
python3 -m venv venv
source venv/bin/activate  # Auf macOS/Linux
# oder auf Windows: venv\Scripts\activate
```

### 3. Abhängigkeiten installieren

```bash
pip install -r requirements.txt
```

### 4. Umgebungsvariablen konfigurieren

Erstellen Sie eine `.env` Datei im Projektverzeichnis:

```bash
cp .env.example .env
```

Öffnen Sie die `.env` Datei und fügen Sie Ihren Google Gemini API Key ein:

```
GEMINI_API_KEY=ihr_echter_api_key_hier
```

## 💻 Verwendung

### Anwendung starten

```bash
streamlit run app.py
```

Die Anwendung öffnet sich automatisch in Ihrem Browser unter `http://localhost:8501`

### Angebot erstellen

1. **Kundenanfrage eingeben**: Fügen Sie die E-Mail oder Anfrage des Kunden ein
2. **Website-URLs eingeben**: 
   - Website des Auftraggebers
   - Website von VerumVita® (vorausgefüllt)
3. **Angebots-Details festlegen**:
   - Ansprechpartner
   - Projekttitel
   - Gültigkeit des Angebots
4. **Bildgenerierung konfigurieren** (optional):
   - Aktivieren/Deaktivieren der Bildgenerierung
   - Bildstil auswählen
5. **"Angebot generieren" klicken**
6. **PDF herunterladen**: Das fertige Angebot als PDF speichern

## 📦 Projektstruktur

```
Angebots-Generierung/
├── app.py                 # Hauptanwendung (Streamlit Interface)
├── gemini_service.py      # Gemini AI Integration & Bildgenerierung
├── web_scraper.py         # Web-Scraping Modul
├── pdf_generator.py       # PDF-Erstellung im VerumVita-Design
├── docx_generator.py      # Word-Erstellung im VerumVita-Design
├── requirements.txt       # Python-Abhängigkeiten
├── .env.example          # Beispiel für Umgebungsvariablen
├── .env                  # Ihre Umgebungsvariablen (nicht in Git)
└── README.md             # Diese Datei
```

## 🔧 Technologie-Stack

- **Frontend/UI**: Streamlit
- **KI/ML**: Google Gemini API (Text & Imagen)
- **Web-Scraping**: BeautifulSoup4, Requests
- **PDF-Generierung**: ReportLab
- **Word-Generierung**: python-docx
- **Bildverarbeitung**: Pillow (PIL)
- **Konfiguration**: python-dotenv

## 📝 Funktionsweise

1. **Eingabe**: Benutzer gibt Kundenanfrage und Website-URLs ein
2. **Web-Scraping**: System analysiert beide Websites automatisch
3. **KI-Analyse**: Gemini AI analysiert alle Informationen und erstellt eine präzise Angebotsbeschreibung mit Markdown-Formatierung
4. **Bildgenerierung**: Optional wird ein professionelles Titelbild generiert
5. **Dokument-Erstellung**: Angebotsbeschreibung wird als kompaktes Dokument (1-2 Seiten) im VerumVita-Design erstellt
   - **PDF-Format**: Professionelles, druckfertiges Dokument
   - **Word-Format**: Vollständig editierbar für individuelle Anpassungen
6. **Download**: Benutzer kann die fertige Angebotsbeschreibung in beiden Formaten herunterladen

## 🆕 Neue Features

### Oktober 2025 - Word-Export
- **Multi-Format-Download**: Angebote jetzt als PDF und Word (.docx) verfügbar
- **Editierbare Dokumente**: Word-Format ermöglicht flexible Nachbearbeitung
- **Identisches Design**: Beide Formate nutzen das VerumVita® Corporate Design
- **Vollständige Formatierung**: Markdown-Formatierung wird in beide Formate konvertiert

### Oktober 2025 - Initial Release

### 1. Angebotsbeschreibung statt vollständigem Angebot
- Kompakte Beschreibung (max. 1-2 DIN A4 Seiten)
- Fokus auf Möglichkeiten und Kernkompetenzen
- Preisspannen statt detaillierter Kalkulationen
- Einladung zum persönlichen Gespräch

### 2. Markdown-Strukturierung
Inspiriert von [llm-markdown](https://github.com/skovy/llm-markdown):
- **Überschriften**: Klare Strukturierung mit `#` und `##`
- **Hervorhebungen**: Wichtige Begriffe mit `**fett**`
- **Formatierung**: Bessere Lesbarkeit durch `*kursiv*` und `_betont_`
- Automatische Konvertierung für PDF-Ausgabe

## 🎯 Anpassungen

### Corporate Design ändern

Die Farben können in `pdf_generator.py` angepasst werden:

```python
COLOR_PRIMARY_GREEN = HexColor("#43AE61")
COLOR_SECONDARY_GREEN = HexColor("#45BA7F")
# etc.
```

### Firmendaten ändern

Die Adresse und Kontaktdaten finden Sie ebenfalls in `pdf_generator.py`:

```python
COMPANY_NAME = "VerumVita®"
COMPANY_ADDRESS = "Karmarschstr. 46"
COMPANY_CITY = "30159 Hannover"
# etc.
```

## 🐛 Fehlerbehebung

### "Kein API-Key gefunden"
- Stellen Sie sicher, dass die `.env` Datei existiert
- Überprüfen Sie, ob `GEMINI_API_KEY` korrekt gesetzt ist

### "Module nicht gefunden"
```bash
pip install -r requirements.txt
```

### Bildgenerierung funktioniert nicht
- Überprüfen Sie Ihre Internetverbindung
- Stellen Sie sicher, dass Ihr API-Key Zugriff auf Imagen hat
- Die Bildgenerierung ist optional und das Angebot wird auch ohne Bild erstellt

## 📄 Lizenz

Dieses Projekt ist für den internen Gebrauch bei VerumVita® entwickelt.

## 👨‍💻 Support

Bei Fragen oder Problemen wenden Sie sich bitte an das VerumVita® IT-Team.

## 🔐 Sicherheitshinweise

- **API-Keys geheim halten**: Teilen Sie niemals Ihre `.env` Datei oder API-Keys
- **Git-Ignore**: Die `.env` Datei sollte nie in Git committed werden
- **Regelmäßige Updates**: Halten Sie die Abhängigkeiten aktuell

## 🚀 Zukünftige Erweiterungen

Mögliche zukünftige Features:
- [ ] Speicherung von Angebots-Vorlagen
- [ ] Automatischer E-Mail-Versand
- [ ] Angebots-Historie und -Verwaltung
- [ ] Multi-Sprach-Unterstützung
- [ ] Integration mit CRM-Systemen
- [ ] Elektronische Signatur

---

**Erstellt mit ❤️ für VerumVita®**
# offers
