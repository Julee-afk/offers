"""
UI-Komponente für Company-Customizer in der Sidebar

Ermöglicht Benutzern das Anpassen der Firmendaten für alle generierten Dokumente.
"""

import streamlit as st
from company_config import CompanyConfig


def initialize_company_state():
    """
    Initialisiert den Session State für Firmendaten mit Standard-Werten
    """
    default_config = CompanyConfig.get_default()
    
    if 'company_name' not in st.session_state:
        st.session_state.company_name = default_config.company_name
    if 'company_address' not in st.session_state:
        st.session_state.company_address = default_config.company_address
    if 'company_city' not in st.session_state:
        st.session_state.company_city = default_config.company_city
    if 'company_phone' not in st.session_state:
        st.session_state.company_phone = default_config.company_phone
    if 'company_email' not in st.session_state:
        st.session_state.company_email = default_config.company_email
    if 'company_web' not in st.session_state:
        st.session_state.company_web = default_config.company_web


def reset_company_to_default():
    """
    Setzt alle Firmendaten auf VerumVita® Standard-Werte zurück
    """
    default_config = CompanyConfig.get_default()
    
    st.session_state.company_name = default_config.company_name
    st.session_state.company_address = default_config.company_address
    st.session_state.company_city = default_config.company_city
    st.session_state.company_phone = default_config.company_phone
    st.session_state.company_email = default_config.company_email
    st.session_state.company_web = default_config.company_web


def get_current_company_config() -> CompanyConfig:
    """
    Holt die aktuelle Company-Konfiguration aus dem Session State
    
    Returns:
        CompanyConfig mit aktuellen Werten aus Session State
    """
    return CompanyConfig.from_session_state(st.session_state)


def render_company_customizer():
    """
    Rendert den Company-Customizer in der Sidebar
    
    Zeigt Eingabefelder für alle Firmendaten mit Validierung
    """
    # Initialisiere Session State falls nötig
    initialize_company_state()
    
    st.markdown("### 🏢 Firmendaten")
    
    with st.expander("⚙️ Firmeninformationen anpassen", expanded=False):
        st.markdown("Passen Sie die Firmendaten für Header und Footer an:")
        
        # Firmenname
        st.session_state.company_name = st.text_input(
            "Firmenname:",
            value=st.session_state.company_name,
            key="company_name_input",
            help="Der Name Ihrer Firma (erscheint in Header/Footer)"
        )
        
        # Adresse
        st.session_state.company_address = st.text_input(
            "Straße & Hausnummer:",
            value=st.session_state.company_address,
            key="company_address_input",
            help="Ihre Geschäftsadresse"
        )
        
        # Stadt
        st.session_state.company_city = st.text_input(
            "PLZ & Stadt:",
            value=st.session_state.company_city,
            key="company_city_input",
            help="Postleitzahl und Stadt"
        )
        
        # Telefon
        st.session_state.company_phone = st.text_input(
            "Telefon:",
            value=st.session_state.company_phone,
            key="company_phone_input",
            help="Ihre Telefonnummer (mit Vorwahl)"
        )
        
        # E-Mail mit Validierung
        email_input = st.text_input(
            "E-Mail:",
            value=st.session_state.company_email,
            key="company_email_input",
            help="Ihre geschäftliche E-Mail-Adresse"
        )
        
        # E-Mail-Validierung
        if email_input:
            if CompanyConfig.validate_email(email_input):
                st.session_state.company_email = email_input
                st.success("✅ Gültige E-Mail-Adresse", icon="✅")
            else:
                st.warning("⚠️ Bitte geben Sie eine gültige E-Mail-Adresse ein (z.B. info@firma.de)", icon="⚠️")
        
        # Website mit Validierung
        web_input = st.text_input(
            "Website:",
            value=st.session_state.company_web,
            key="company_web_input",
            help="Ihre Website (z.B. www.firma.de)"
        )
        
        # Website-Validierung
        if web_input:
            if CompanyConfig.validate_website(web_input):
                st.session_state.company_web = web_input
                st.success("✅ Gültige Website-URL", icon="✅")
            else:
                st.warning("⚠️ Bitte geben Sie eine gültige Website ein (z.B. www.firma.de)", icon="⚠️")
        
        st.markdown("---")
        
        # Reset-Button
        if st.button("🔄 Auf VerumVita®-Standard zurücksetzen", use_container_width=True, key="reset_company"):
            reset_company_to_default()
            st.success("✅ Firmendaten auf Standard zurückgesetzt!")
            st.rerun()
        
        st.markdown("---")
        
        # Vorschau der aktuellen Firmendaten
        st.markdown("**📋 Aktuelle Firmendaten:**")
        current_config = get_current_company_config()
        
        st.markdown(f"""
        <div style='background-color: #f0f0f0; padding: 15px; border-radius: 5px; font-size: 12px;'>
            <b>{current_config.company_name}</b><br>
            {current_config.company_address}<br>
            {current_config.company_city}<br>
            {current_config.company_phone}<br>
            {current_config.company_email}<br>
            {current_config.company_web}
        </div>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    # Test-Modus
    print("=== Company Customizer UI Demo ===\n")
    
    # Simuliere Session State
    class MockSessionState:
        def __init__(self):
            self.data = {}
        
        def get(self, key, default=None):
            return self.data.get(key, default)
        
        def __setitem__(self, key, value):
            self.data[key] = value
        
        def __getitem__(self, key):
            return self.data[key]
        
        def __contains__(self, key):
            return key in self.data
    
    mock_state = MockSessionState()
    
    # Initialisiere
    print("Initialisiere Standard-Daten...")
    default = CompanyConfig.get_default()
    mock_state['company_name'] = default.company_name
    mock_state['company_email'] = default.company_email
    
    # Teste get_current_company_config
    print("\nAktuelle Config:")
    config = CompanyConfig.from_session_state(mock_state)
    print(f"  Name: {config.company_name}")
    print(f"  E-Mail: {config.company_email}")
    print(f"  Gültig: {config.is_valid()}")
