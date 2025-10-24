# Logo-Integration in Angebotsbeschreibungen

## ✅ Implementierte Änderungen

### 1. Logo im Header (PDF und Word)
Das VerumVita®-Logo wird jetzt automatisch im Header aller generierten Angebotsbeschreibungen angezeigt.

#### PDF-Dokumente (`pdf_generator.py`)
- Logo wird im grünen Header-Bereich links angezeigt
- Automatische Skalierung auf 3cm Breite
- Fallback auf Firmenname-Text, falls Logo nicht verfügbar

#### Word-Dokumente (`docx_generator.py`)
- Logo wird in der linken Spalte des Headers angezeigt
- Automatische Skalierung auf 3cm Breite
- Fallback auf Firmenname-Text, falls Logo nicht verfügbar

### 2. Logo-Dateien
Das Logo wird in zwei Formaten benötigt:

- **`public/logo.svg`** - Original SVG-Datei (Vektorformat)
- **`public/logo.png`** - PNG-Version für Word und PDF (automatisch erstellt)

### 3. Automatische PNG-Konvertierung
Das Skript `convert_logo.py` konvertiert automatisch `logo.svg` zu `logo.png`:

```bash
python3 convert_logo.py
```

**Unterstützte Konvertierungstools:**
- qlmanage (native macOS) ✓
- rsvg-convert (via Homebrew)
- ImageMagick convert
- Inkscape

## 🎨 Design-Spezifikationen

Basierend auf den Canva-Vorlagen:

### Header-Layout
```
┌─────────────────────────────────────────────────────────────┐
│  [Logo]                              Adresse                 │
│                                      Stadt                    │
│                                      Email                    │
└─────────────────────────────────────────────────────────────┘
```

### Farben (VerumVita® Corporate Design)
- **Primärfarbe Grün**: `#43AE61`
- **Sekundärfarbe Grün**: `#45BA7F`
- **Primärfarbe Grau**: `#5D646C`
- **Sekundärfarbe Grau**: `#939BA0`

### Schriftart
- **Oswald** (mit Helvetica als Fallback)

## 🔧 Weitere Änderungen

### Entfernte Elemente
- ❌ Angebotsnummer (entfernt aus PDF und Word)
- ✅ Nur noch Datum wird angezeigt

### Schriftart
- ✅ Alle Texte verwenden jetzt 'Oswald' (mit Helvetica als Fallback im PDF)

## 📝 Verwendung

Die Logo-Integration funktioniert automatisch bei der Angebotserstellung:

```python
# In app.py wird automatisch das Logo verwendet
pdf_generator = PDFGenerator()
docx_generator = DocxGenerator()
```

**Keine Änderungen am Workflow erforderlich!**

## 🐛 Fehlerbehebung

### Logo wird nicht angezeigt?

1. **Überprüfe, ob logo.png existiert:**
   ```bash
   ls -la public/logo.png
   ```

2. **Konvertiere logo.svg erneut:**
   ```bash
   python3 convert_logo.py
   ```

3. **Manuelle Konvertierung:**
   - Öffne `public/logo.svg` in einem Grafikprogramm
   - Exportiere als PNG (800px Breite empfohlen)
   - Speichere als `public/logo.png`

### Fallback-Modus
Falls das Logo nicht geladen werden kann, wird automatisch der Firmenname "VerumVita®" als Text angezeigt.

## 📦 Abhängigkeiten

Keine zusätzlichen Python-Pakete erforderlich!
- PDF: Verwendet `reportlab` (bereits installiert)
- Word: Verwendet `python-docx` (bereits installiert)

## 🎉 Ergebnis

Alle generierten Angebotsbeschreibungen enthalten jetzt:
- ✅ VerumVita®-Logo im Header
- ✅ Keine Angebotsnummer
- ✅ Oswald-Schriftart
- ✅ Professionelles Corporate Design

---

**Erstellt am:** 23. Oktober 2025
**Version:** 2.2.0
