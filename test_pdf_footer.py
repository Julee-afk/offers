#!/usr/bin/env python3
"""
Test-Skript für PDF-Generator mit Footer und korrekten Grüntönen
Überprüft die Implementierung von Header, Footer und Icon-Darstellung
"""

from pdf_generator import PDFGenerator
import os

def test_pdf_generation():
    """Generiert ein Test-PDF mit allen neuen Features"""
    
    print("🧪 Starte PDF-Test...")
    print("=" * 60)
    
    # Test-Inhalte
    offer_content = {
        'introduction': '''
# Willkommen bei VerumVita®

Vielen Dank für Ihr Interesse an unseren Dienstleistungen. Wir freuen uns, Ihnen mit dieser Angebotsbeschreibung einen ersten Überblick über unsere Lösungsansätze zu geben.

## Ihre Anforderungen

Basierend auf Ihrer Anfrage haben wir eine maßgeschneiderte Lösung entwickelt, die perfekt zu Ihren Bedürfnissen passt.
''',
        'capabilities': [
            '**Umfassende Beratung** in allen relevanten Bereichen',
            '**Individuelle Lösungen** für Ihre spezifischen Anforderungen',
            '**Professionelle Umsetzung** mit erfahrenen Experten',
            '**Kontinuierliche Betreuung** während der gesamten Projektlaufzeit'
        ],
        'approach': '''
## Unser Lösungsansatz

Wir verfolgen einen **ganzheitlichen Ansatz**, der folgende Phasen umfasst:

1. **Analyse-Phase**: Detaillierte Erfassung Ihrer Anforderungen
2. **Konzept-Phase**: Entwicklung eines maßgeschneiderten Lösungskonzepts
3. **Umsetzungs-Phase**: Professionelle Implementierung
4. **Betreuungs-Phase**: Kontinuierliche Unterstützung und Optimierung
''',
        'scope_estimate': '''
## Projektumfang und Zeitrahmen

Das Projekt wird voraussichtlich **3-4 Monate** in Anspruch nehmen. Der genaue Umfang wird in einem persönlichen Gespräch konkretisiert.
''',
        'investment_range': '''
## Investitionsrahmen

Der voraussichtliche Investitionsrahmen für dieses Projekt liegt bei **15.000 - 25.000 EUR** (netto).

*Die finale Preisgestaltung erfolgt nach detaillierter Anforderungsanalyse.*
''',
        'call_to_action': '''
## Nächste Schritte

Wir würden uns freuen, Ihre Anforderungen in einem persönlichen Gespräch zu besprechen.

**Kontaktieren Sie uns gerne:**
- Per E-Mail: info@verumvita.de
- Telefonisch: +49 (0) 511 874 59 101

Wir freuen uns auf Ihre Rückmeldung!
'''
    }
    
    # Test-Parameter
    project_title = "Test-Projekt: Beratungsleistungen Digital Health"
    contact_person = "Herr/Frau Mustermann"
    validity_days = 30
    
    print(f"📋 Projekttitel: {project_title}")
    print(f"👤 Ansprechpartner: {contact_person}")
    print(f"📅 Gültigkeit: {validity_days} Tage")
    print()
    
    # PDF Generator initialisieren
    print("🔧 Initialisiere PDF-Generator...")
    pdf_generator = PDFGenerator()
    
    # Icons-Datei prüfen
    icons_path = os.path.join(os.path.dirname(__file__), 'public', 'icons.png')
    if os.path.exists(icons_path):
        print(f"✅ Icons gefunden: {icons_path}")
        # Dateigröße anzeigen
        size = os.path.getsize(icons_path)
        print(f"   Dateigröße: {size:,} bytes")
    else:
        print(f"⚠️  Icons NICHT gefunden: {icons_path}")
    
    print()
    
    # PDF erstellen
    print("📄 Generiere Test-PDF...")
    try:
        pdf_path = pdf_generator.create_offer_pdf(
            offer_content=offer_content,
            project_title=project_title,
            contact_person=contact_person,
            validity_days=validity_days,
            image_path=None  # Kein Titelbild für den Test
        )
        
        print(f"✅ PDF erfolgreich erstellt!")
        print(f"📁 Speicherort: {pdf_path}")
        
        # Dateigröße anzeigen
        size = os.path.getsize(pdf_path)
        print(f"📊 Dateigröße: {size:,} bytes ({size/1024:.1f} KB)")
        
        print()
        print("=" * 60)
        print("🎉 TEST ERFOLGREICH!")
        print()
        print("Überprüfen Sie bitte:")
        print("  ✓ Header mit Icons in einheitlichem Grünton (#43AE61)")
        print("  ✓ Footer mit Kontaktinformationen auf allen Seiten")
        print("  ✓ Footer hat denselben Grünton wie Header")
        print("  ✓ Seitenzahl im Footer rechtsbündig")
        print()
        print(f"➡️  Öffnen Sie die Datei: {pdf_path}")
        
        return pdf_path
        
    except Exception as e:
        print(f"❌ Fehler bei der PDF-Erstellung: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    test_pdf_generation()
