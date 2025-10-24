#!/usr/bin/env python3
"""
Skript zum Entfernen der grünen Hintergrund-Pixel aus icons.png
Behält nur die weißen Icon-Symbole und macht den Rest transparent
"""

from PIL import Image
import os

def remove_green_background():
    """Entfernt grüne Pixel und macht sie transparent"""
    
    icons_path = 'public/icons.png'
    backup_path = 'public/icons_backup.png'
    
    print(f"🔧 Lade Bild: {icons_path}")
    img = Image.open(icons_path)
    
    # Backup erstellen
    if not os.path.exists(backup_path):
        img.save(backup_path)
        print(f"💾 Backup erstellt: {backup_path}")
    
    # Konvertiere zu RGBA
    img = img.convert('RGBA')
    data = img.getdata()
    
    new_data = []
    green_removed = 0
    white_kept = 0
    
    # Grünton-Range definieren (für #43AE61 und ähnliche)
    # RGB(67, 174, 97) mit etwas Toleranz
    for item in data:
        r, g, b, a = item
        
        # Wenn Pixel grünlich ist (ungefähr #43AE61)
        # Toleranz: R 40-100, G 150-200, B 70-120
        if (40 <= r <= 100 and 150 <= g <= 200 and 70 <= b <= 120):
            # Mache transparent
            new_data.append((0, 0, 0, 0))
            green_removed += 1
        # Wenn Pixel bereits transparent oder fast transparent
        elif a < 10:
            new_data.append((0, 0, 0, 0))
        # Wenn Pixel weiß oder hell ist (Icons)
        elif r > 200 and g > 200 and b > 200:
            # Behalte weiß, aber stelle sicher dass es opak ist
            new_data.append((255, 255, 255, 255))
            white_kept += 1
        else:
            # Andere Farben behalten (für Anti-Aliasing etc.)
            new_data.append(item)
    
    img.putdata(new_data)
    img.save(icons_path)
    
    print(f"✅ Bild aktualisiert!")
    print(f"   🟢 Grüne Pixel entfernt: {green_removed:,}")
    print(f"   ⚪ Weiße Pixel behalten: {white_kept:,}")
    print(f"   📁 Gespeichert: {icons_path}")
    print()
    print("Die Icons erscheinen jetzt weiß auf dem grünen Header-Hintergrund!")

if __name__ == "__main__":
    remove_green_background()
