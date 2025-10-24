# Company-Customizer & Impressum - Requirements & Implementierungsplan

## 📋 Anforderungen

### Funktionale Anforderungen

#### 1. Company-Daten Anpassung
- **FR-01**: Benutzer kann Firmendaten für Header/Footer anpassen
- **FR-02**: Eingabefelder für alle relevanten Firmendaten
- **FR-03**: Standard-Daten sind VerumVita® Firmendaten
- **FR-04**: Company-Customizer ist in beiden Apps verfügbar (Angebots-Generator & Markdown-Konverter)
- **FR-05**: Daten werden persistent in Session State gespeichert

#### 2. Anpassbare Firmendaten
Die folgenden Firmeninformationen sollen individuell anpassbar sein:

**Basisdaten:**
- **FR-06**: Firmenname (z.B. "VerumVita®")
- **FR-07**: Straße und Hausnummer (z.B. "Karmarschstr. 46")
- **FR-08**: PLZ und Stadt (z.B. "30159 Hannover")
- **FR-09**: Telefonnummer (z.B. "Tel: +49 (0) 511 874 59 101")
- **FR-10**: E-Mail-Adresse (z.B. "info@verumvita.de")
- **FR-11**: Website (z.B. "www.verumvita.de")

#### 3. Impressum
- **FR-12**: Separates Impressum in der App-Navigation
- **FR-13**: Entwickler-Informationen (Julian Jaschinger)
- **FR-14**: Backlinks zu wichtigsten Projekten
- **FR-15**: Lizenz-Informationen (Open Source)
- **FR-16**: Kontakt-Informationen für Support

#### 4. Persistenz & Verwaltung
- **FR-17**: Company-Daten bleiben während der Session erhalten (Session State)
- **FR-18**: "Zurücksetzen" Button für VerumVita®-Standard-Daten
- **FR-19**: Daten-Vorschau in der UI
- **FR-20**: Company-Daten werden an PDF- und Word-Generatoren übergeben

#### 5. Benutzeroberfläche
- **FR-21**: Company-Customizer in ausklappbarem Bereich in der Sidebar (wie Farb-Customizer)
- **FR-22**: Übersichtliche Gruppierung der Eingabefelder
- **FR-23**: Validierung von E-Mail und Website-Format
- **FR-24**: Klare Beschriftung der Felder

### Nicht-Funktionale Anforderungen

#### Usability
- **NFR-01**: Intuitive Bedienung ohne Schulung
- **NFR-02**: Responsive Design für verschiedene Bildschirmgrößen
- **NFR-03**: Validierung mit hilfreichen Fehlermeldungen

#### Wartbarkeit
- **NFR-04**: Zentrale Company-Daten-Verwaltung (DRY-Prinzip)
- **NFR-05**: Klare Trennung zwischen UI und Business Logic
- **NFR-06**: Gut dokumentierter Code

#### Kompatibilität
- **NFR-07**: Funktioniert in allen bestehenden Modulen (PDF, Word, Markdown)
- **NFR-08**: Rückwärtskompatibel (alte Funktionen bleiben intakt)

## 🏗️ Architektur

### Komponenten-Übersicht

```
┌─────────────────────────────────────────────────────────────┐
│                     Streamlit UI Layer                       │
│  ┌─────────────────────┐      ┌─────────────────────┐       │
│  │   main_app.py       │      │ markdown_converter_ │       │
│  │   (Company-Custom.) │      │ app.py (Company-C.) │       │
│  └─────────┬───────────┘      └─────────┬───────────┘       │
│            │                             │                   │
│            │  ┌────────────────────┐     │                  │
│            └──┤  impressum.py      │◄────┘                  │
│               │  (Impressum-Seite) │                         │
│               └────────────────────┘                         │
└────────────┼──────────────────────────────┼─────────────────┘
             │                              │
             └──────────┬───────────────────┘
                        │
                        ▼
             ┌─────────────────────┐
             │ company_config.py   │ ◄─── Zentrale Company-Daten
             │  (CompanyConfig)    │
             └──────────┬──────────┘
                        │
        ┌───────────────┼───────────────┐
        │               │               │
        ▼               ▼               ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│pdf_generator │ │docx_generator│ │markdown_*    │
│   .py        │ │   .py        │ │generators    │
└──────────────┘ └──────────────┘ └──────────────┘
```

### Datenfluss

1. **Benutzer gibt Firmendaten ein** → UI (Streamlit Text Inputs)
2. **Daten werden gespeichert** → Session State
3. **CompanyConfig-Objekt erstellt** → Aus Session State
4. **CompanyConfig übergeben** → An Generator (PDF/Word)
5. **Generator verwendet Firmendaten** → Header/Footer in Dokumenten

## 📁 Dateien

### Neu zu erstellen

#### 1. `company_config.py`
**Zweck**: Zentrale Firmendaten-Verwaltung und -konfiguration

**Klassen**:
```python
@dataclass
class CompanyConfig:
    """Zentrale Company-Konfiguration für alle Generatoren"""
    
    # Default: VerumVita® Company Data
    company_name: str = "VerumVita®"
    company_address: str = "Karmarschstr. 46"
    company_city: str = "30159 Hannover"
    company_phone: str = "Tel: +49 (0) 511 874 59 101"
    company_email: str = "info@verumvita.de"
    company_web: str = "www.verumvita.de"
    
    @staticmethod
    def from_session_state(st_session_state) -> CompanyConfig
    
    @staticmethod
    def get_default() -> CompanyConfig
    
    def to_dict() -> dict
    
    @staticmethod
    def validate_email(email: str) -> bool
    
    @staticmethod
    def validate_website(website: str) -> bool
    
    def validate_all() -> Dict[str, bool]
```

#### 2. `company_customizer_ui.py`
**Zweck**: UI-Komponente für Company-Customizer in Sidebar

**Funktionen**:
```python
def render_company_customizer() -> None:
    """Rendert den Company-Customizer in der Sidebar"""

def reset_company_to_default() -> None:
    """Setzt alle Firmendaten auf VerumVita®-Standard zurück"""

def get_current_company_config() -> CompanyConfig:
    """Holt aktuelle Company-Config aus Session State"""
```

#### 3. `pages/Impressum.py`
**Zweck**: Impressum-Seite mit Entwickler-Informationen

**Inhalt**:
- Entwickler: Julian Jaschinger
- Projekt-Beschreibung (Open Source)
- Links zu Haupt-Projekten (verumvita.de)
- Lizenz-Informationen
- Kontakt für Support/Issues
- Disclaimer

### Anzupassen

#### 4. `main_app.py`
**Änderungen**:
- Import `CompanyConfig` und `company_customizer_ui`
- Session State für Company-Daten initialisieren
- Company-Customizer UI in Sidebar hinzufügen (nach Farb-Customizer)
- CompanyConfig an Generatoren übergeben
- "Impressum" Button in Sidebar-Navigation

**Neue Integration**:
```python
# In Sidebar
with st.sidebar:
    # ... Farb-Customizer ...
    render_company_customizer()  # NEU
    
    # Navigation
    if st.button("ℹ️ Impressum"):
        st.session_state.selected_app = "impressum"
```

#### 5. `markdown_converter_app.py`
**Änderungen**:
- Analog zu `main_app.py`
- Company-Customizer UI
- CompanyConfig an Generatoren übergeben

#### 6. `pdf_generator.py`
**Änderungen**:
- `__init__` erweitern: `def __init__(self, color_config=None, company_config=None)`
- Company-Konstanten durch `company_config` ersetzen
- Rückwärtskompatibilität: Default auf VerumVita® wenn None

**Betroffene Stellen**:
```python
# Alt:
COMPANY_NAME = "VerumVita®"
COMPANY_ADDRESS = "Karmarschstr. 46"
# ...

# Neu:
self.company_name = self.company_config.company_name
self.company_address = self.company_config.company_address
# ...
```

**Betroffene Methoden**:
- `__init__`: CompanyConfig Parameter hinzufügen
- `_draw_header`: Company-Daten aus config nutzen
- `_draw_footer`: Company-Daten aus config nutzen

#### 7. `docx_generator.py`
**Änderungen**:
- Analog zu `pdf_generator.py`
- Company-Konstanten durch Config ersetzen

**Betroffene Methoden**:
- `__init__`: CompanyConfig Parameter
- `_add_header`: Company-Daten aus config
- `_add_footer`: Company-Daten aus config

#### 8. `markdown_pdf_generator.py`
**Änderungen**:
- `create_pdf_from_markdown` Funktion: company_config Parameter
- An PDFGenerator übergeben

#### 9. `markdown_docx_generator.py`
**Änderungen**:
- `create_docx_from_markdown` Funktion: company_config Parameter
- An DocxGenerator übergeben

## 🎨 UI-Design

### Company-Customizer Sidebar-Abschnitt

```
┌────────────────────────────────┐
│ 🏢 Firmendaten                 │
│                                │
│ ┌──────────────────────────┐  │
│ │ ⚙️ Firmeninformationen    │  │ ◄── Expander
│ └──────────────────────────┘  │
│                                │
│ Wenn aufgeklappt:              │
│                                │
│ Firmenname:                    │
│ [VerumVita®____________]       │
│                                │
│ Straße & Hausnummer:           │
│ [Karmarschstr. 46______]       │
│                                │
│ PLZ & Stadt:                   │
│ [30159 Hannover________]       │
│                                │
│ Telefon:                       │
│ [Tel: +49 (0) 511...__]        │
│                                │
│ E-Mail:                        │
│ [info@verumvita.de_____]       │
│ ✅ Gültige E-Mail              │
│                                │
│ Website:                       │
│ [www.verumvita.de______]       │
│ ✅ Gültige URL                 │
│                                │
│ [🔄 Auf Standard zurücksetzen] │
└────────────────────────────────┘
```

### Impressum-Seite

```
┌────────────────────────────────────────────────────┐
│ 📜 Impressum                                       │
│                                                    │
│ ## Entwickler                                      │
│ **Julian Jaschinger**                              │
│ Software-Entwickler                                │
│                                                    │
│ ## Über dieses Projekt                             │
│ VerumVita® Dokumenten-Suite ist ein Open-Source   │
│ Projekt für professionelle Dokumentenerstellung    │
│ mit KI-Unterstützung.                              │
│                                                    │
│ ## Projekte                                        │
│ 🌐 [VerumVita®](https://verumvita.de)             │
│                                                    │
│ ## Lizenz                                          │
│ MIT License - Frei verwendbar                      │
│                                                    │
│ ## Support & Kontakt                               │
│ Bei Fragen oder Problemen:                         │
│ - GitHub Issues: [Link]                            │
│ - E-Mail: [Kontakt]                                │
│                                                    │
│ ## Disclaimer                                      │
│ Dieses Tool wird "as-is" bereitgestellt.           │
│ Keine Garantie für Vollständigkeit oder            │
│ Richtigkeit der generierten Inhalte.               │
└────────────────────────────────────────────────────┘
```

## 🧪 Test-Szenarien

### Test 1: Standard-Daten (VerumVita®)
**Schritte**:
1. App starten ohne Änderungen
2. Dokument erstellen
3. **Erwartung**: VerumVita®-Daten in Header/Footer

### Test 2: Eigene Firmendaten eingeben
**Schritte**:
1. Company-Customizer öffnen
2. Alle Felder mit eigenen Daten füllen
3. Dokument erstellen (PDF & Word)
4. **Erwartung**: Eigene Firmendaten in Dokumenten

### Test 3: E-Mail-Validierung
**Schritte**:
1. Ungültige E-Mail eingeben (ohne @)
2. **Erwartung**: Fehlermeldung/Warnung

### Test 4: Website-Validierung
**Schritte**:
1. Ungültige URL eingeben (ohne Protokoll/Format)
2. **Erwartung**: Fehlermeldung/Warnung

### Test 5: Zurücksetzen
**Schritte**:
1. Firmendaten ändern
2. "Zurücksetzen" klicken
3. Dokument erstellen
4. **Erwartung**: VerumVita®-Standard-Daten

### Test 6: Session-Persistenz
**Schritte**:
1. Firmendaten ändern
2. Zwischen Apps wechseln (Angebots-Gen ↔ Markdown)
3. **Erwartung**: Firmendaten bleiben erhalten

### Test 7: PDF & Word Konsistenz
**Schritte**:
1. Custom-Firmendaten setzen
2. PDF und Word erstellen
3. **Erwartung**: Beide haben identische Firmendaten

### Test 8: Impressum anzeigen
**Schritte**:
1. "Impressum" in Navigation klicken
2. **Erwartung**: Impressum-Seite mit allen Infos
3. Links funktionieren

### Test 9: Kombination Farben + Firmendaten
**Schritte**:
1. Farben anpassen
2. Firmendaten anpassen
3. Dokument erstellen
4. **Erwartung**: Beide Custom-Einstellungen angewendet

## 📝 Implementierungsreihenfolge

### Phase 1: Basis-Infrastruktur ✅
1. ✅ `company_config.py` erstellen
2. ✅ Tests für CompanyConfig schreiben
3. ✅ CompanyConfig in Session State integrieren

### Phase 2: UI-Integration ✅
4. ✅ `company_customizer_ui.py` erstellen
5. ✅ Company-Customizer in `main_app.py` integrieren
6. ✅ Company-Customizer in `markdown_converter_app.py` integrieren
7. ✅ Reset-Funktion implementieren
8. ✅ Validierung (E-Mail, Website) implementieren

### Phase 3: Generator-Anpassung ✅
9. ✅ `pdf_generator.py` anpassen (CompanyConfig Parameter)
10. ✅ `docx_generator.py` anpassen (CompanyConfig Parameter)
11. ✅ `markdown_pdf_generator.py` anpassen
12. ✅ `markdown_docx_generator.py` anpassen

### Phase 4: Impressum ✅
13. ✅ `pages/Impressum.py` erstellen
14. ✅ Impressum in Navigation integrieren
15. ✅ Impressum-Layout & Content

### Phase 5: Testing & Refinement ✅
16. ✅ Manuelle Tests aller Szenarien
17. ✅ Bug-Fixes
18. ✅ UI-Verbesserungen (falls nötig)
19. ✅ Dokumentation aktualisieren

## 🎯 Akzeptanzkriterien

- ✅ AC-01: Benutzer kann alle Firmendaten über UI anpassen
- ✅ AC-02: Standard-Daten sind VerumVita® Firmendaten
- ✅ AC-03: Firmendaten werden korrekt in PDF angewendet
- ✅ AC-04: Firmendaten werden korrekt in Word angewendet
- ✅ AC-05: Firmendaten bleiben in Session erhalten
- ✅ AC-06: Reset-Funktion stellt Standard wieder her
- ✅ AC-07: E-Mail und Website werden validiert
- ✅ AC-08: Impressum ist in Navigation verfügbar
- ✅ AC-09: Impressum zeigt alle erforderlichen Informationen
- ✅ AC-10: Beide Apps haben Company-Customizer
- ✅ AC-11: Keine Fehler bei Standard-Verwendung (ohne Custom)
- ✅ AC-12: Farb-Customizer und Company-Customizer funktionieren zusammen
- ✅ AC-13: Code ist dokumentiert und wartbar

## 📚 Dokumentations-Updates

Nach Implementierung aktualisieren:
- ✅ `README.md`: Neue Feature-Beschreibung (Open Source Hinweis)
- ✅ `CHANGELOG.md`: Version 2.3.0 Entry
- ✅ Neue Datei: `COMPANY_CUSTOMIZER_GUIDE.md` (Benutzer-Anleitung)

## 🔧 Technische Details

### E-Mail-Validierung
```python
import re

def validate_email(email: str) -> bool:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
```

### Website-Validierung
```python
def validate_website(website: str) -> bool:
    # Einfache Validierung (mit/ohne Protokoll)
    pattern = r'^(https?://)?(www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}.*$'
    return bool(re.match(pattern, website))
```

### Session State Keys
```python
# Company-Daten
'company_name'
'company_address'
'company_city'
'company_phone'
'company_email'
'company_web'
```

## ⚠️ Risiken & Mitigationen

### Risiko 1: Ungültige Eingaben
**Mitigation**: Validierung mit hilfreichen Fehlermeldungen

### Risiko 2: Zu lange Firmennamen (Layout-Probleme)
**Mitigation**: Automatische Schriftgrößen-Anpassung in Generatoren

### Risiko 3: Inkompatibilität mit altem Code
**Mitigation**: Rückwärtskompatibilität durch Optional-Parameter

### Risiko 4: Session-Verlust beim Neuladen
**Mitigation**: Benutzer-Hinweis, dass Daten nicht dauerhaft gespeichert werden

---

**Erstellt**: 24. Oktober 2025  
**Version**: 1.0  
**Status**: Bereit zur Implementierung  
**Entwickler**: Julian Jaschinger
