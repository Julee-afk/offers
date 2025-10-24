"""
Zentrale Farb-Konfiguration für VerumVita® Dokumenten-Suite

Diese Klasse verwaltet alle Farbeinstellungen für PDF- und Word-Dokumente.
Standard-Farben entsprechen dem VerumVita® Corporate Design.
"""

import re
from dataclasses import dataclass, asdict
from typing import Dict, Tuple, Optional


@dataclass
class ColorConfig:
    """
    Zentrale Farb-Konfiguration für alle Generatoren
    
    Alle Farben im Hex-Format (#RRGGBB)
    Standard-Farben: VerumVita® Corporate Design
    """
    
    # Dokument-Struktur
    header_background: str = "#43AE61"  # VerumVita Primär-Grün
    footer_background: str = "#43AE61"  # VerumVita Primär-Grün
    
    # Überschriften
    heading_1: str = "#43AE61"  # VerumVita Primär-Grün
    heading_2: str = "#43AE61"  # VerumVita Primär-Grün
    heading_3: str = "#43AE61"  # VerumVita Primär-Grün
    
    # Text
    main_text: str = "#5D646C"       # VerumVita Primär-Grau
    emphasized_text: str = "#939BA0" # VerumVita Sekundär-Grau
    small_text: str = "#939BA0"      # VerumVita Sekundär-Grau
    
    # Interface (für Streamlit UI)
    button_color: str = "#43AE61"    # VerumVita Primär-Grün
    button_hover: str = "#45BA7F"    # VerumVita Sekundär-Grün
    
    @staticmethod
    def get_default() -> 'ColorConfig':
        """
        Gibt eine ColorConfig mit VerumVita Standard-Farben zurück
        
        Returns:
            ColorConfig mit Default-Werten
        """
        return ColorConfig()
    
    @staticmethod
    def from_session_state(session_state) -> 'ColorConfig':
        """
        Erstellt ColorConfig aus Streamlit Session State
        
        Args:
            session_state: Streamlit Session State Object
            
        Returns:
            ColorConfig mit Werten aus Session State oder Defaults
        """
        return ColorConfig(
            header_background=session_state.get('color_header_bg', "#43AE61"),
            footer_background=session_state.get('color_footer_bg', "#43AE61"),
            heading_1=session_state.get('color_h1', "#43AE61"),
            heading_2=session_state.get('color_h2', "#43AE61"),
            heading_3=session_state.get('color_h3', "#43AE61"),
            main_text=session_state.get('color_main_text', "#5D646C"),
            emphasized_text=session_state.get('color_emphasized', "#939BA0"),
            small_text=session_state.get('color_small', "#939BA0"),
            button_color=session_state.get('color_button', "#43AE61"),
            button_hover=session_state.get('color_button_hover', "#45BA7F")
        )
    
    def to_dict(self) -> Dict[str, str]:
        """
        Konvertiert ColorConfig in Dictionary
        
        Returns:
            Dictionary mit allen Farbwerten
        """
        return asdict(self)
    
    def to_rgb_dict(self) -> Dict[str, Tuple[int, int, int]]:
        """
        Konvertiert alle Hex-Farben in RGB-Tupel (für Word)
        
        Returns:
            Dictionary mit RGB-Werten
        """
        return {
            key: self.hex_to_rgb(value)
            for key, value in self.to_dict().items()
        }
    
    @staticmethod
    def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
        """
        Konvertiert Hex-Farbe in RGB-Tupel
        
        Args:
            hex_color: Farbe im Format #RRGGBB
            
        Returns:
            RGB-Tupel (R, G, B) mit Werten 0-255
            
        Raises:
            ValueError: Wenn Hex-Format ungültig ist
        """
        if not ColorConfig.is_valid_hex(hex_color):
            raise ValueError(f"Ungültiger Hex-Code: {hex_color}")
        
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
    
    @staticmethod
    def is_valid_hex(hex_color: str) -> bool:
        """
        Validiert Hex-Farbcode
        
        Args:
            hex_color: Zu prüfender Farbcode
            
        Returns:
            True wenn gültig, False sonst
        """
        pattern = r'^#[0-9A-Fa-f]{6}$'
        return bool(re.match(pattern, hex_color))
    
    def validate_all(self) -> Dict[str, bool]:
        """
        Validiert alle Farbcodes
        
        Returns:
            Dictionary mit Validierungsergebnissen für jeden Farbwert
        """
        return {
            key: self.is_valid_hex(value)
            for key, value in self.to_dict().items()
        }
    
    def get_invalid_colors(self) -> list:
        """
        Gibt Liste aller ungültigen Farbcodes zurück
        
        Returns:
            Liste von Schlüsseln mit ungültigen Farbcodes
        """
        validation = self.validate_all()
        return [key for key, is_valid in validation.items() if not is_valid]


# Vordefinierte Farbschemata (optional für zukünftige Erweiterungen)
class ColorSchemes:
    """Vordefinierte Farbschemata"""
    
    VERUMVITA = ColorConfig.get_default()
    
    PROFESSIONAL_BLUE = ColorConfig(
        header_background="#1E3A8A",
        footer_background="#1E3A8A",
        heading_1="#1E3A8A",
        heading_2="#2563EB",
        heading_3="#3B82F6",
        main_text="#1F2937",
        emphasized_text="#6B7280",
        small_text="#9CA3AF",
        button_color="#2563EB",
        button_hover="#1D4ED8"
    )
    
    ELEGANT_PURPLE = ColorConfig(
        header_background="#6B21A8",
        footer_background="#6B21A8",
        heading_1="#6B21A8",
        heading_2="#7C3AED",
        heading_3="#8B5CF6",
        main_text="#1F2937",
        emphasized_text="#6B7280",
        small_text="#9CA3AF",
        button_color="#7C3AED",
        button_hover="#6D28D9"
    )
    
    MODERN_ORANGE = ColorConfig(
        header_background="#C2410C",
        footer_background="#C2410C",
        heading_1="#C2410C",
        heading_2="#EA580C",
        heading_3="#F97316",
        main_text="#1F2937",
        emphasized_text="#6B7280",
        small_text="#9CA3AF",
        button_color="#EA580C",
        button_hover="#C2410C"
    )
    
    @staticmethod
    def get_all_schemes() -> Dict[str, ColorConfig]:
        """Gibt alle verfügbaren Farbschemata zurück"""
        return {
            "VerumVita (Standard)": ColorSchemes.VERUMVITA,
            "Professionelles Blau": ColorSchemes.PROFESSIONAL_BLUE,
            "Elegantes Lila": ColorSchemes.ELEGANT_PURPLE,
            "Modernes Orange": ColorSchemes.MODERN_ORANGE
        }


if __name__ == "__main__":
    # Beispiel-Verwendung
    print("=== ColorConfig Demo ===\n")
    
    # Standard-Config
    default_config = ColorConfig.get_default()
    print("Default ColorConfig:")
    print(f"  Header: {default_config.header_background}")
    print(f"  H1: {default_config.heading_1}")
    print(f"  Text: {default_config.main_text}\n")
    
    # RGB-Konversion
    print("RGB-Konversion:")
    rgb_dict = default_config.to_rgb_dict()
    print(f"  Header RGB: {rgb_dict['header_background']}\n")
    
    # Validierung
    print("Validierung:")
    print(f"  Alle gültig: {len(default_config.get_invalid_colors()) == 0}\n")
    
    # Verfügbare Schemata
    print("Verfügbare Farbschemata:")
    for name in ColorSchemes.get_all_schemes().keys():
        print(f"  - {name}")
