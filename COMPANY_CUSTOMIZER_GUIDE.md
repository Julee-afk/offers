# Company-Customizer - Benutzeranleitung

## 🏢 Übersicht

Der Company-Customizer ermöglicht es Ihnen, die Firmendaten in allen generierten Dokumenten (PDF und Word) individuell anzupassen. Die Standard-Daten entsprechen VerumVita® Firmendaten, können aber für Ihre eigene Firma angepasst werden.

## 📍 Wo finde ich den Company-Customizer?

Der Company-Customizer befindet sich in der **Sidebar** (linke Seitenleiste) der Anwendung:

1. Navigieren Sie zum **Angebots-Generator** oder **Markdown-Konverter**
2. In der Sidebar erscheint ein ausklappbarer Bereich: **🏢 Firmendaten**
3. Klicken Sie auf "⚙️ Firmeninformationen anpassen", um ihn zu öffnen

> **Hinweis**: Auf der Startseite ist der Company-Customizer nicht verfügbar, da dort keine Dokumente erstellt werden.

## 🎯 Funktionen

### 1. Firmendaten anpassen

Sie können folgende Firmendaten individuell anpassen:

#### Basisdaten
- **Firmenname**: Der Name Ihrer Firma (erscheint in Header/Footer)
- **Straße & Hausnummer**: Ihre Geschäftsadresse
- **PLZ & Stadt**: Postleitzahl und Stadt
- **Telefon**: Ihre Telefonnummer (mit Vorwahl)
- **E-Mail**: Ihre geschäftliche E-Mail-Adresse
- **Website**: Ihre Website (z.B. www.firma.de)

### 2. Validierung

Der Company-Customizer validiert automatisch Ihre Eingaben:

#### E-Mail-Validierung
- ✅ **Gültig**: Zeigt grünes Häkchen
- ⚠️ **Ungültig**: Zeigt Warnung mit Hinweis

**Beispiele für gültige E-Mails**:
- `info@firma.de`
- `kontakt@example.com`
- `name.nachname@firma-gmbh.de`

#### Website-Validierung
- ✅ **Gültig**: Zeigt grünes Häkchen
- ⚠️ **Ungültig**: Zeigt Warnung mit Hinweis

**Beispiele für gültige Websites**:
- `www.firma.de`
- `firma.de`
- `https://www.firma.de`
- `firma.com/de`

### 3. Vorschau

Unten im Company-Customizer sehen Sie eine **Live-Vorschau** Ihrer aktuellen Firmendaten:

```
VerumVita®
Karmarschstr. 46
30159 Hannover
Tel: +49 (0) 511 874 59 101
info@verumvita.de
www.verumvita.de
```

Die Vorschau aktualisiert sich automatisch bei jeder Änderung.

### 4. Zurücksetzen

Mit dem Button **🔄 Auf VerumVita®-Standard zurücksetzen** können Sie jederzeit alle Firmendaten auf die VerumVita® Standard-Daten zurücksetzen.

## 🔄 Workflow

### Typischer Ablauf

1. **App öffnen** → Zum Angebots-Generator oder Markdown-Konverter navigieren
2. **Firmendaten anpassen** (optional):
   - Company-Customizer in Sidebar öffnen
   - Alle relevanten Felder ausfüllen
   - Validierung prüfen (grüne Häkchen)
3. **Vorschau prüfen** → Kontrollieren Sie die Firmen-Vorschau
4. **Dokument erstellen** → Klicken Sie auf "Generieren" / "Dokumente erstellen"
5. **Download** → PDF und Word haben Ihre Firmendaten in Header/Footer

### Firmendaten bleiben erhalten

Die gewählten Firmendaten bleiben während Ihrer gesamten Sitzung erhalten:

- ✅ Beim Wechsel zwischen Apps (Angebots-Gen ↔ Markdown)
- ✅ Bei mehrfacher Dokument-Erstellung
- ❌ **Nicht** nach Schließen der App (müssen neu eingestellt werden)

## 💼 Beispiele

### Beispiel 1: Eigene Firma einrichten

**Szenario**: Sie möchten die App für Ihre eigene Firma nutzen

1. Company-Customizer öffnen
2. Alle Felder mit Ihren Firmendaten ausfüllen:
   - Firmenname: `Ihre Firma GmbH`
   - Adresse: `Hauptstraße 1`
   - Stadt: `12345 Musterstadt`
   - Telefon: `Tel: +49 (0) 123 456 789`
   - E-Mail: `info@ihre-firma.de` (✅ Validierung prüfen)
   - Website: `www.ihre-firma.de` (✅ Validierung prüfen)
3. Vorschau prüfen
4. Angebot erstellen

**Ergebnis**: Alle Dokumente enthalten Ihre Firmendaten

### Beispiel 2: Verschiedene Firmen für verschiedene Kunden

**Szenario**: Sie erstellen Dokumente für verschiedene Niederlassungen

**Kunde A (München)**:
1. Firmendaten auf München-Niederlassung einstellen
2. Dokument erstellen und herunterladen
3. Firmendaten ändern

**Kunde B (Berlin)**:
1. Firmendaten auf Berlin-Niederlassung einstellen
2. Dokument erstellen und herunterladen

### Beispiel 3: Zurück zu VerumVita®-Standard

**Szenario**: Sie haben Firmendaten geändert und möchten zurück zum Standard

1. Company-Customizer öffnen
2. Auf **🔄 Auf VerumVita®-Standard zurücksetzen** klicken
3. Alle Felder sind wieder auf VerumVita®-Daten

## 📋 Best Practices

### Tipp 1: Vollständige Daten

Füllen Sie alle Felder aus, um professionelle Dokumente zu erstellen. Fehlende Informationen können den Gesamteindruck beeinträchtigen.

### Tipp 2: Validierung beachten

Achten Sie auf die grünen Häkchen (✅) bei E-Mail und Website. Ungültige Daten können zu Fehlern führen.

### Tipp 3: Konsistenz

Verwenden Sie konsistente Formatierungen:
- **Telefon**: Immer mit Vorwahl (z.B. `Tel: +49 (0) 511...`)
- **Website**: Mit oder ohne `www.` (entscheiden Sie sich für eine Variante)

### Tipp 4: Firmendaten notieren

Da die Firmendaten nicht dauerhaft gespeichert werden, notieren Sie sich Ihre häufig verwendeten Firmendaten für schnelles Ausfüllen.

## 🔧 Technische Details

### Wo werden die Firmendaten verwendet?

Die Firmendaten werden in beiden Formaten (PDF & Word) **identisch** angewendet:

**PDF-Dokumente**:
- Header: Firmenname (Fallback, wenn Icons fehlen) + Adresse (rechtsbündig)
- Footer: Vollständige Kontaktdaten (zentriert)

**Word-Dokumente**:
- Header: Firmenname (Fallback, wenn Icons fehlen) + Adresse (rechtsbündig)
- Footer: Vollständige Kontaktdaten (zentriert)

### Persistenz

- **Session State**: Firmendaten werden in Streamlit Session State gespeichert
- **Keine dauerhafte Speicherung**: Nach App-Neustart sind Standard-Daten aktiv
- **Zukünftig geplant**: Speichern von benutzerdefinierten Firmen-Profilen

## 🐛 Fehlerbehebung

### Problem: Firmendaten werden nicht angewendet

**Lösung**:
1. Prüfen Sie, ob der Company-Customizer sichtbar ist (nur in Apps, nicht auf Startseite)
2. Erstellen Sie das Dokument neu
3. Überprüfen Sie die Validierung (grüne Häkchen)

### Problem: Ungültige E-Mail-Adresse

**Symptom**: Rote Warnung unter E-Mail-Feld

**Lösung**:
- E-Mail muss Format `name@domain.tld` haben
- Beispiele: `info@firma.de`, `kontakt@example.com`
- **Nicht erlaubt**: E-Mails ohne `@` oder ohne Domain-Endung

### Problem: Ungültige Website

**Symptom**: Rote Warnung unter Website-Feld

**Lösung**:
- Website muss gültiges Format haben
- Mit `www`: `www.firma.de`
- Ohne `www`: `firma.de`
- Mit Protokoll: `https://firma.de`
- **Nicht erlaubt**: Nur Protokoll ohne Domain (z.B. `https://`)

### Problem: Firmendaten nach App-Neustart weg

**Verhalten**: Das ist normal!

**Lösung**:
- Firmendaten sind **nicht** dauerhaft gespeichert
- Notieren Sie sich Ihre Standard-Firmendaten
- Oder nutzen Sie die Zurücksetzen-Funktion für VerumVita®-Standard

## 🔒 Open Source

### Ihre eigene Firma als Standard

Als Open-Source-Nutzer können Sie die Standard-Firmendaten in `company_config.py` ändern:

```python
@dataclass
class CompanyConfig:
    # Ändern Sie hier die Standard-Werte
    company_name: str = "Ihre Firma GmbH"
    company_address: str = "Ihre Straße 1"
    company_city: str = "12345 Ihre Stadt"
    company_phone: str = "Tel: +49 (0) 123..."
    company_email: str = "info@ihre-firma.de"
    company_web: str = "www.ihre-firma.de"
```

Nach der Änderung sind Ihre Firmendaten die neuen Standard-Werte.

## 📞 Support

Bei Fragen oder Problemen:

- **E-Mail**: info@verumvita.de
- **GitHub**: [Repository Issues](https://github.com/Julee-afk/offers/issues)
- **Dokumentation**: `README.md`, `CHANGELOG.md`

---

**Version**: 1.0  
**Datum**: 24. Oktober 2025  
**Entwickler**: Julian Jaschinger  
**Projekt**: VerumVita® Dokumenten-Suite
