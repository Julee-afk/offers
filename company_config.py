"""
Zentrale Firmendaten-Konfiguration für VerumVita® Dokumenten-Suite

Diese Klasse verwaltet alle Firmeninformationen für PDF- und Word-Dokumente.
Standard-Daten entsprechen VerumVita® Firmendaten.
"""

import re
from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class CompanyConfig:
    """
    Zentrale Firmendaten-Konfiguration für alle Generatoren
    
    Alle Felder als Strings
    Standard-Daten: VerumVita® Firmendaten
    """
    
    # Firmenbasisdaten
    company_name: str = "VerumVita®"
    company_address: str = "Karmarschstr. 46"
    company_city: str = "30159 Hannover"
    company_phone: str = "Tel: +49 (0) 511 874 59 101"
    company_email: str = "info@verumvita.de"
    company_web: str = "www.verumvita.de"
    
    @staticmethod
    def get_default() -> 'CompanyConfig':
        """
        Gibt eine CompanyConfig mit VerumVita® Standard-Daten zurück
        
        Returns:
            CompanyConfig mit Default-Werten
        """
        return CompanyConfig()
    
    @staticmethod
    def from_session_state(session_state) -> 'CompanyConfig':
        """
        Erstellt CompanyConfig aus Streamlit Session State
        
        Args:
            session_state: Streamlit Session State Object
            
        Returns:
            CompanyConfig mit Werten aus Session State oder Defaults
        """
        return CompanyConfig(
            company_name=session_state.get('company_name', "VerumVita®"),
            company_address=session_state.get('company_address', "Karmarschstr. 46"),
            company_city=session_state.get('company_city', "30159 Hannover"),
            company_phone=session_state.get('company_phone', "Tel: +49 (0) 511 874 59 101"),
            company_email=session_state.get('company_email', "info@verumvita.de"),
            company_web=session_state.get('company_web', "www.verumvita.de")
        )
    
    def to_dict(self) -> Dict[str, str]:
        """
        Konvertiert CompanyConfig in Dictionary
        
        Returns:
            Dictionary mit allen Firmendaten
        """
        return asdict(self)
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Validiert E-Mail-Adresse
        
        Args:
            email: Zu prüfende E-Mail-Adresse
            
        Returns:
            True wenn gültig, False sonst
        """
        # Einfaches E-Mail-Pattern (name@domain.tld)
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_website(website: str) -> bool:
        """
        Validiert Website-URL
        
        Args:
            website: Zu prüfende Website-URL
            
        Returns:
            True wenn gültig, False sonst
        """
        # Einfaches Website-Pattern (mit/ohne Protokoll, mit/ohne www)
        # Akzeptiert: www.example.com, example.com, https://example.com
        pattern = r'^(https?://)?(www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(/.*)?$'
        return bool(re.match(pattern, website))
    
    def validate_all(self) -> Dict[str, bool]:
        """
        Validiert alle kritischen Felder (E-Mail, Website)
        
        Returns:
            Dictionary mit Validierungsergebnissen
        """
        return {
            'email': self.validate_email(self.company_email),
            'website': self.validate_website(self.company_web)
        }
    
    def get_invalid_fields(self) -> list:
        """
        Gibt Liste aller ungültigen Felder zurück
        
        Returns:
            Liste von Feldnamen mit ungültigen Werten
        """
        validation = self.validate_all()
        return [key for key, is_valid in validation.items() if not is_valid]
    
    def is_valid(self) -> bool:
        """
        Prüft ob alle Felder gültig sind
        
        Returns:
            True wenn alle Felder gültig, False sonst
        """
        return len(self.get_invalid_fields()) == 0


# Vordefinierte Firmen-Templates (optional für zukünftige Erweiterungen)
class CompanyTemplates:
    """Vordefinierte Firmen-Templates"""
    
    VERUMVITA = CompanyConfig.get_default()
    
    EXAMPLE_COMPANY = CompanyConfig(
        company_name="Muster GmbH",
        company_address="Beispielstraße 123",
        company_city="12345 Musterstadt",
        company_phone="Tel: +49 (0) 123 456 789",
        company_email="info@muster-gmbh.de",
        company_web="www.muster-gmbh.de"
    )
    
    @staticmethod
    def get_all_templates() -> Dict[str, CompanyConfig]:
        """Gibt alle verfügbaren Templates zurück"""
        return {
            "VerumVita® (Standard)": CompanyTemplates.VERUMVITA,
            "Beispiel-Firma": CompanyTemplates.EXAMPLE_COMPANY
        }


if __name__ == "__main__":
    # Beispiel-Verwendung
    print("=== CompanyConfig Demo ===\n")
    
    # Standard-Config
    default_config = CompanyConfig.get_default()
    print("Default CompanyConfig:")
    print(f"  Name: {default_config.company_name}")
    print(f"  Adresse: {default_config.company_address}")
    print(f"  E-Mail: {default_config.company_email}\n")
    
    # Validierung
    print("Validierung:")
    print(f"  E-Mail gültig: {default_config.validate_email(default_config.company_email)}")
    print(f"  Website gültig: {default_config.validate_website(default_config.company_web)}")
    print(f"  Alle Felder gültig: {default_config.is_valid()}\n")
    
    # Ungültige Daten testen
    invalid_config = CompanyConfig(
        company_name="Test",
        company_address="Test",
        company_city="Test",
        company_phone="Test",
        company_email="keine-email",  # Ungültig
        company_web="keine-url"        # Ungültig
    )
    print("Ungültige CompanyConfig:")
    print(f"  Ungültige Felder: {invalid_config.get_invalid_fields()}")
    print(f"  Ist gültig: {invalid_config.is_valid()}\n")
    
    # Verfügbare Templates
    print("Verfügbare Templates:")
    for name in CompanyTemplates.get_all_templates().keys():
        print(f"  - {name}")
