# Farb-Customizer - Requirements & Implementierungsplan

## 📋 Anforderungen

### Funktionale Anforderungen

#### 1. Farb-Auswahl
- **FR-01**: Benutzer kann Farben für verschiedene Dokumentelemente anpassen
- **FR-02**: Farbauswahl erfolgt über Farbpalette (Color Picker) in der UI
- **FR-03**: Farbauswahl erfolgt alternativ über Hex-Code-Eingabe (#RRGGBB Format)
- **FR-04**: Standard-Farben sind VerumVita Corporate Design Farben
- **FR-05**: Farb-Customizer ist in beiden Apps verfügbar (Angebots-Generator & Markdown-Konverter)

#### 2. Anpassbare Elemente
Die folgenden Elemente sollen individuell anpassbar sein:

**Dokument-Struktur:**
- **FR-06**: Header-Hintergrund
- **FR-07**: Footer-Hintergrund
- **FR-08**: Überschrift 1 (H1)
- **FR-09**: Überschrift 2 (H2)
- **FR-10**: Überschrift 3 (H3)
- **FR-11**: Fließtext / Haupttext
- **FR-12**: Betonter/Hervorgehobener Text
- **FR-13**: Kleinerer Text / Metadaten
- **FR-14**: Button-Farbe (in Streamlit UI)

#### 3. Persistenz & Verwaltung
- **FR-15**: Farb-Einstellungen bleiben während der Session erhalten (Session State)
- **FR-16**: "Zurücksetzen" Button für Standard-Farben (VerumVita)
- **FR-17**: Farb-Vorschau in der UI vor Dokumenterstellung
- **FR-18**: Farb-Einstellungen werden an PDF- und Word-Generatoren übergeben

#### 4. Benutzeroberfläche
- **FR-19**: Farb-Customizer in ausklappbarem Bereich in der Sidebar
- **FR-20**: Übersichtliche Gruppierung der Farb-Optionen
- **FR-21**: Visuelle Vorschau der aktuell gewählten Farben
- **FR-22**: Klare Beschriftung der einzelnen Farbfelder

### Nicht-Funktionale Anforderungen

#### Performance
- **NFR-01**: Farb-Änderungen in Echtzeit ohne Verzögerung
- **NFR-02**: Keine Performance-Einbußen bei PDF/Word-Generierung

#### Usability
- **NFR-03**: Intuitive Bedienung ohne Schulung
- **NFR-04**: Responsive Design für verschiedene Bildschirmgrößen
- **NFR-05**: Farbkontraste müssen ausreichend für Lesbarkeit sein (Optional: Warnungen)

#### Wartbarkeit
- **NFR-06**: Zentrale Farbverwaltung (DRY-Prinzip)
- **NFR-07**: Klare Trennung zwischen UI und Business Logic
- **NFR-08**: Gut dokumentierter Code

#### Kompatibilität
- **NFR-09**: Funktioniert in allen bestehenden Modulen (PDF, Word, Markdown)
- **NFR-10**: Rückwärtskompatibel (alte Funktionen bleiben intakt)

## 🏗️ Architektur

### Komponenten-Übersicht

```
┌─────────────────────────────────────────────────────────────┐
│                     Streamlit UI Layer                       │
│  ┌─────────────────────┐      ┌─────────────────────┐       │
│  │   main_app.py       │      │ markdown_converter_ │       │
│  │   (Farb-Customizer) │      │ app.py (Farb-Custom)│       │
│  └─────────┬───────────┘      └─────────┬───────────┘       │
└────────────┼──────────────────────────────┼─────────────────┘
             │                              │
             └──────────┬───────────────────┘
                        │
                        ▼
             ┌─────────────────────┐
             │  color_config.py    │ ◄─── Zentrale Farbverwaltung
             │  (ColorConfig)      │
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

1. **Benutzer wählt Farbe** → UI (Streamlit Color Picker)
2. **Farbe wird gespeichert** → Session State
3. **ColorConfig-Objekt erstellt** → Aus Session State
4. **ColorConfig übergeben** → An Generator (PDF/Word)
5. **Generator verwendet Farben** → Dokument-Erstellung

## 📁 Dateien

### Neu zu erstellen

#### 1. `color_config.py`
**Zweck**: Zentrale Farbverwaltung und -konfiguration

**Klassen**:
```python
class ColorConfig:
    """Zentrale Farb-Konfiguration für alle Generatoren"""
    
    # Default: VerumVita Colors
    header_background: str = "#43AE61"
    footer_background: str = "#43AE61"
    heading_1: str = "#43AE61"
    heading_2: str = "#43AE61"
    heading_3: str = "#43AE61"
    main_text: str = "#5D646C"
    emphasized_text: str = "#939BA0"
    small_text: str = "#939BA0"
    button_color: str = "#43AE61"
    button_hover: str = "#45BA7F"
    
    @staticmethod
    def from_session_state(st_session_state) -> ColorConfig
    
    @staticmethod
    def get_default() -> ColorConfig
    
    def to_dict() -> dict
    
    def to_rgb() -> dict  # Für Word (RGB statt Hex)
```

### Anzupassen

#### 2. `main_app.py`
**Änderungen**:
- Import `ColorConfig`
- Session State für Farb-Einstellungen initialisieren
- Farb-Customizer UI in Sidebar hinzufügen (ausklappbar)
- ColorConfig an Generatoren übergeben

**Neue Funktionen**:
```python
def render_color_customizer() -> None
    """Rendert den Farb-Customizer in der Sidebar"""
    
def reset_colors_to_default() -> None
    """Setzt alle Farben auf VerumVita-Standard zurück"""
```

#### 3. `markdown_converter_app.py`
**Änderungen**:
- Gleiche Änderungen wie `main_app.py`
- Farb-Customizer UI
- ColorConfig an Markdown-Generatoren übergeben

#### 4. `pdf_generator.py`
**Änderungen**:
- `__init__` erweitern: `def __init__(self, color_config: ColorConfig = None)`
- Farben aus `color_config` verwenden statt Hard-Coded Constants
- Rückwärtskompatibilität: Default auf VerumVita wenn None

**Betroffene Methoden**:
- `__init__`: ColorConfig Parameter hinzufügen
- `_create_custom_styles`: Farben aus config nutzen
- `_draw_header`: Header-Farbe aus config
- `_draw_footer`: Footer-Farbe aus config

#### 5. `docx_generator.py`
**Änderungen**:
- Analog zu `pdf_generator.py`
- RGB-Konversion aus ColorConfig

**Betroffene Methoden**:
- `__init__`: ColorConfig Parameter
- `_add_header`: Header-Farbe
- `_add_footer`: Footer-Farbe
- Alle Textstil-Methoden

#### 6. `markdown_pdf_generator.py`
**Änderungen**:
- Erbt von `PDFGenerator`
- ColorConfig an Eltern-Klasse übergeben
- `create_pdf_from_markdown` Funktion: color_config Parameter

#### 7. `markdown_docx_generator.py`
**Änderungen**:
- Analog zu `markdown_pdf_generator.py`
- `create_docx_from_markdown` Funktion: color_config Parameter

## 🎨 UI-Design

### Farb-Customizer Sidebar-Abschnitt

```
┌────────────────────────────────┐
│ 🎨 Farb-Anpassungen           │
│                                │
│ ┌──────────────────────────┐  │
│ │ ⚙️ Erweiterte Einstellungen│  │ ◄── Expander
│ └──────────────────────────┘  │
│                                │
│ Wenn aufgeklappt:              │
│                                │
│ **Dokument-Struktur**          │
│ Header-Hintergrund: [🎨][Hex]  │
│ Footer-Hintergrund: [🎨][Hex]  │
│                                │
│ **Überschriften**              │
│ Überschrift 1 (H1): [🎨][Hex]  │
│ Überschrift 2 (H2): [🎨][Hex]  │
│ Überschrift 3 (H3): [🎨][Hex]  │
│                                │
│ **Text**                       │
│ Haupttext:          [🎨][Hex]  │
│ Betonter Text:      [🎨][Hex]  │
│ Kleintext:          [🎨][Hex]  │
│                                │
│ **Interface**                  │
│ Button-Farbe:       [🎨][Hex]  │
│ Button-Hover:       [🎨][Hex]  │
│                                │
│ [🔄 Auf Standard zurücksetzen] │
│                                │
│ **Vorschau:**                  │
│ [Farbvorschau-Box]             │
└────────────────────────────────┘

[🎨] = Color Picker Widget
[Hex] = Text Input (#RRGGBB)
```

## 🧪 Test-Szenarien

### Test 1: Standard-Farben
**Schritte**:
1. App starten
2. Dokument erstellen ohne Farb-Änderungen
3. **Erwartung**: VerumVita Corporate Design

### Test 2: Einzelne Farbe ändern
**Schritte**:
1. Nur H1-Farbe auf #FF0000 ändern
2. Dokument erstellen
3. **Erwartung**: Nur H1 ist rot, Rest VerumVita

### Test 3: Alle Farben ändern
**Schritte**:
1. Alle Farben individuell ändern
2. Dokument erstellen (PDF & Word)
3. **Erwartung**: Beide Dokumente mit Custom-Farben

### Test 4: Zurücksetzen
**Schritte**:
1. Farben ändern
2. "Zurücksetzen" klicken
3. Dokument erstellen
4. **Erwartung**: VerumVita Standard-Farben

### Test 5: Session-Persistenz
**Schritte**:
1. Farben ändern
2. Zwischen Apps wechseln (Angebots-Gen ↔ Markdown)
3. **Erwartung**: Farben bleiben erhalten

### Test 6: Ungültige Hex-Codes
**Schritte**:
1. Ungültigen Hex-Code eingeben (#ZZZZZZ)
2. **Erwartung**: Fehlermeldung oder Fallback auf Default

### Test 7: PDF & Word Konsistenz
**Schritte**:
1. Custom-Farben setzen
2. PDF und Word erstellen
3. **Erwartung**: Beide haben identische Farben

## 📝 Implementierungsreihenfolge

### Phase 1: Basis-Infrastruktur
1. ✅ `color_config.py` erstellen
2. ✅ Tests für ColorConfig schreiben
3. ✅ ColorConfig in Session State integrieren

### Phase 2: UI-Integration
4. ✅ Farb-Customizer UI in `main_app.py` erstellen
5. ✅ Farb-Customizer UI in `markdown_converter_app.py` erstellen
6. ✅ Reset-Funktion implementieren
7. ✅ Farb-Vorschau implementieren

### Phase 3: Generator-Anpassung
8. ✅ `pdf_generator.py` anpassen (ColorConfig Parameter)
9. ✅ `docx_generator.py` anpassen (ColorConfig Parameter)
10. ✅ `markdown_pdf_generator.py` anpassen
11. ✅ `markdown_docx_generator.py` anpassen

### Phase 4: Testing & Refinement
12. ✅ Manuelle Tests aller Szenarien
13. ✅ Bug-Fixes
14. ✅ UI-Verbesserungen (falls nötig)
15. ✅ Dokumentation aktualisieren

## 🎯 Akzeptanzkriterien

- ✅ AC-01: Benutzer kann alle definierten Farben über UI anpassen
- ✅ AC-02: Standard-Farben sind VerumVita Corporate Design
- ✅ AC-03: Farben werden korrekt in PDF angewendet
- ✅ AC-04: Farben werden korrekt in Word angewendet
- ✅ AC-05: Farben bleiben in Session erhalten
- ✅ AC-06: Reset-Funktion stellt Standard wieder her
- ✅ AC-07: Beide Apps (Angebots-Gen & Markdown) haben Farb-Customizer
- ✅ AC-08: Keine Fehler bei Standard-Verwendung (ohne Custom)
- ✅ AC-09: Keine Performance-Einbußen
- ✅ AC-10: Code ist dokumentiert und wartbar

## 📚 Dokumentations-Updates

Nach Implementierung aktualisieren:
- ✅ `README.md`: Neue Feature-Beschreibung
- ✅ `CHANGELOG.md`: Version 2.2.0 Entry
- ✅ Neue Datei: `COLOR_CUSTOMIZER_GUIDE.md` (Benutzer-Anleitung)

## 🔧 Technische Details

### Streamlit Color Picker
```python
st.color_picker(
    label="Überschrift 1 (H1)",
    value="#43AE61",  # Default
    key="color_h1"
)
```

### Hex-Validation
```python
import re

def is_valid_hex(hex_color: str) -> bool:
    pattern = r'^#[0-9A-Fa-f]{6}$'
    return bool(re.match(pattern, hex_color))
```

### RGB-Konversion (für Word)
```python
def hex_to_rgb(hex_color: str) -> tuple:
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
```

## ⚠️ Risiken & Mitigationen

### Risiko 1: Farb-Kontrast zu gering
**Mitigation**: Optional Warnungen bei schlechtem Kontrast (WCAG-Check)

### Risiko 2: Ungültige Hex-Codes
**Mitigation**: Validierung + Fehlermeldung + Fallback

### Risiko 3: Performance bei vielen Farb-Änderungen
**Mitigation**: Nur bei "Generieren" anwenden, nicht bei jeder Änderung

### Risiko 4: Inkompatibilität mit altem Code
**Mitigation**: Rückwärtskompatibilität durch Optional-Parameter

---

**Erstellt**: 24. Oktober 2025  
**Version**: 1.0  
**Status**: Bereit zur Implementierung
