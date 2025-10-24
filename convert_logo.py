#!/usr/bin/env python3
"""
Konvertiert logo.svg zu logo.png für PDF und Word-Dokumente

Da pycairo komplexe Systemabhängigkeiten hat, verwenden wir alternative Methoden.
"""
import os
import subprocess

def convert_svg_to_png():
    """Konvertiert das SVG-Logo in ein PNG-Format"""
    logo_svg = os.path.join('public', 'logo.svg')
    logo_png = os.path.join('public', 'logo.png')
    
    if not os.path.exists(logo_svg):
        print(f"❌ Logo nicht gefunden: {logo_svg}")
        return False
    
    if os.path.exists(logo_png):
        print(f"✓ PNG-Logo existiert bereits: {logo_png}")
        return True
    
    print("Versuche logo.svg zu logo.png zu konvertieren...")
    
    # Versuch 1: qlmanage (native macOS Tool)
    try:
        print("• Versuche qlmanage (macOS)...")
        subprocess.run([
            'qlmanage',
            '-t',
            '-s', '800',
            '-o', 'public',
            logo_svg
        ], check=True, capture_output=True)
        
        # qlmanage erstellt eine .png.png Datei, umbenennen
        ql_output = os.path.join('public', 'logo.svg.png')
        if os.path.exists(ql_output):
            os.rename(ql_output, logo_png)
            print(f"✓ Logo erfolgreich mit qlmanage konvertiert: {logo_png}")
            return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"  qlmanage fehlgeschlagen: {e}")
    
    # Versuch 2: rsvg-convert (kann via Homebrew installiert werden)
    try:
        print("• Versuche rsvg-convert...")
        subprocess.run([
            'rsvg-convert',
            '-w', '800',
            '-o', logo_png,
            logo_svg
        ], check=True, capture_output=True)
        print(f"✓ Logo erfolgreich mit rsvg-convert konvertiert: {logo_png}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"  rsvg-convert fehlgeschlagen: {e}")
    
    # Versuch 3: ImageMagick convert
    try:
        print("• Versuche ImageMagick convert...")
        subprocess.run([
            'convert',
            '-background', 'none',
            '-size', '800x800',
            logo_svg,
            logo_png
        ], check=True, capture_output=True)
        print(f"✓ Logo erfolgreich mit ImageMagick konvertiert: {logo_png}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"  ImageMagick fehlgeschlagen: {e}")
    
    # Versuch 4: Inkscape
    try:
        print("• Versuche Inkscape...")
        subprocess.run([
            'inkscape',
            logo_svg,
            '--export-filename=' + logo_png,
            '--export-width=800'
        ], check=True, capture_output=True)
        print(f"✓ Logo erfolgreich mit Inkscape konvertiert: {logo_png}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"  Inkscape fehlgeschlagen: {e}")
    
    print("\n❌ Automatische Konvertierung fehlgeschlagen.")
    print("\n💡 Bitte konvertiere das Logo manuell:")
    print("   1. Öffne public/logo.svg in einem Grafikprogramm (z.B. Preview, GIMP, Photoshop)")
    print("   2. Exportiere/Speichere es als PNG")
    print("   3. Speichere es unter: public/logo.png")
    print("   4. Empfohlene Breite: 800px")
    print("\n📦 Oder installiere ein Konvertierungstool:")
    print("   brew install librsvg")
    print("   brew install imagemagick")
    print("   brew install inkscape")
    return False

if __name__ == "__main__":
    success = convert_svg_to_png()
    if success:
        print("\n✅ Logo-Konvertierung erfolgreich!")
    else:
        print("\n⚠️ Bitte logo.png manuell erstellen.")
