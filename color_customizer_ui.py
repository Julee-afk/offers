"""
Streamlit UI-Komponente für den Farb-Customizer
Ermöglicht Benutzern, Farben für Dokumente anzupassen
"""

import streamlit as st
from color_config import ColorConfig, ColorSchemes


def render_color_customizer():
    """
    Rendert den Farb-Customizer in der Sidebar
    Initialisiert Session State und zeigt Color Picker
    """
    
    # Session State initialisieren (falls noch nicht geschehen)
    _initialize_color_session_state()
    
    # Farb-Customizer in Expander
    with st.expander("🎨 Farb-Anpassungen", expanded=False):
        st.markdown("**Passen Sie die Dokumentfarben an**")
        st.markdown("---")
        
        # Voreingestellte Farbschemata
        st.markdown("**📋 Farbschemata**")
        schemes = ColorSchemes.get_all_schemes()
        scheme_names = list(schemes.keys())
        
        selected_scheme = st.selectbox(
            "Vordefiniertes Schema wählen:",
            options=scheme_names,
            key="color_scheme_selector",
            help="Wählen Sie ein vordefiniertes Farbschema oder passen Sie einzelne Farben unten an"
        )
        
        if st.button("🔄 Schema anwenden", key="apply_scheme"):
            _apply_color_scheme(schemes[selected_scheme])
            st.success(f"✅ Schema '{selected_scheme}' angewendet!")
            st.rerun()
        
        st.markdown("---")
        
        # Dokument-Struktur
        st.markdown("**📄 Dokument-Struktur**")
        col1, col2 = st.columns(2)
        
        with col1:
            st.session_state.color_header_bg = st.color_picker(
                "Header-Hintergrund",
                value=st.session_state.color_header_bg,
                key="picker_header_bg"
            )
        
        with col2:
            st.session_state.color_footer_bg = st.color_picker(
                "Footer-Hintergrund",
                value=st.session_state.color_footer_bg,
                key="picker_footer_bg"
            )
        
        st.markdown("---")
        
        # Überschriften
        st.markdown("**📝 Überschriften**")
        col1, col2 = st.columns(2)
        
        with col1:
            st.session_state.color_h1 = st.color_picker(
                "Überschrift 1 (H1)",
                value=st.session_state.color_h1,
                key="picker_h1"
            )
            
            st.session_state.color_h3 = st.color_picker(
                "Überschrift 3 (H3)",
                value=st.session_state.color_h3,
                key="picker_h3"
            )
        
        with col2:
            st.session_state.color_h2 = st.color_picker(
                "Überschrift 2 (H2)",
                value=st.session_state.color_h2,
                key="picker_h2"
            )
        
        st.markdown("---")
        
        # Text-Farben
        st.markdown("**✍️ Text**")
        col1, col2 = st.columns(2)
        
        with col1:
            st.session_state.color_main_text = st.color_picker(
                "Haupttext",
                value=st.session_state.color_main_text,
                key="picker_main_text"
            )
            
            st.session_state.color_small = st.color_picker(
                "Kleintext / Metadaten",
                value=st.session_state.color_small,
                key="picker_small"
            )
        
        with col2:
            st.session_state.color_emphasized = st.color_picker(
                "Betonter Text",
                value=st.session_state.color_emphasized,
                key="picker_emphasized"
            )
        
        st.markdown("---")
        
        # Interface-Farben
        st.markdown("**🖥️ Interface**")
        col1, col2 = st.columns(2)
        
        with col1:
            st.session_state.color_button = st.color_picker(
                "Button-Farbe",
                value=st.session_state.color_button,
                key="picker_button"
            )
        
        with col2:
            st.session_state.color_button_hover = st.color_picker(
                "Button-Hover",
                value=st.session_state.color_button_hover,
                key="picker_button_hover"
            )
        
        st.markdown("---")
        
        # Reset-Button
        if st.button("🔄 Auf VerumVita-Standard zurücksetzen", key="reset_colors", use_container_width=True):
            reset_colors_to_default()
            st.success("✅ Farben zurückgesetzt!")
            st.rerun()
        
        st.markdown("---")
        
        # Farbvorschau
        st.markdown("**👁️ Vorschau**")
        _render_color_preview()


def _initialize_color_session_state():
    """Initialisiert Session State mit VerumVita Standard-Farben"""
    default_config = ColorConfig.get_default()
    
    if 'color_header_bg' not in st.session_state:
        st.session_state.color_header_bg = default_config.header_background
    if 'color_footer_bg' not in st.session_state:
        st.session_state.color_footer_bg = default_config.footer_background
    if 'color_h1' not in st.session_state:
        st.session_state.color_h1 = default_config.heading_1
    if 'color_h2' not in st.session_state:
        st.session_state.color_h2 = default_config.heading_2
    if 'color_h3' not in st.session_state:
        st.session_state.color_h3 = default_config.heading_3
    if 'color_main_text' not in st.session_state:
        st.session_state.color_main_text = default_config.main_text
    if 'color_emphasized' not in st.session_state:
        st.session_state.color_emphasized = default_config.emphasized_text
    if 'color_small' not in st.session_state:
        st.session_state.color_small = default_config.small_text
    if 'color_button' not in st.session_state:
        st.session_state.color_button = default_config.button_color
    if 'color_button_hover' not in st.session_state:
        st.session_state.color_button_hover = default_config.button_hover


def reset_colors_to_default():
    """Setzt alle Farben auf VerumVita Standard-Werte zurück"""
    default_config = ColorConfig.get_default()
    
    st.session_state.color_header_bg = default_config.header_background
    st.session_state.color_footer_bg = default_config.footer_background
    st.session_state.color_h1 = default_config.heading_1
    st.session_state.color_h2 = default_config.heading_2
    st.session_state.color_h3 = default_config.heading_3
    st.session_state.color_main_text = default_config.main_text
    st.session_state.color_emphasized = default_config.emphasized_text
    st.session_state.color_small = default_config.small_text
    st.session_state.color_button = default_config.button_color
    st.session_state.color_button_hover = default_config.button_hover


def _apply_color_scheme(color_config: ColorConfig):
    """Wendet ein Farbschema auf den Session State an"""
    st.session_state.color_header_bg = color_config.header_background
    st.session_state.color_footer_bg = color_config.footer_background
    st.session_state.color_h1 = color_config.heading_1
    st.session_state.color_h2 = color_config.heading_2
    st.session_state.color_h3 = color_config.heading_3
    st.session_state.color_main_text = color_config.main_text
    st.session_state.color_emphasized = color_config.emphasized_text
    st.session_state.color_small = color_config.small_text
    st.session_state.color_button = color_config.button_color
    st.session_state.color_button_hover = color_config.button_hover


def _render_color_preview():
    """Zeigt eine Vorschau der aktuellen Farbeinstellungen"""
    st.markdown(f"""
    <div style="background-color: {st.session_state.color_header_bg}; padding: 15px; border-radius: 5px; margin-bottom: 10px;">
        <p style="color: white; margin: 0; font-weight: bold;">Header/Footer</p>
    </div>
    
    <div style="padding: 15px; border: 1px solid #ddd; border-radius: 5px;">
        <h1 style="color: {st.session_state.color_h1}; font-size: 20px; margin: 5px 0;">Überschrift 1</h1>
        <h2 style="color: {st.session_state.color_h2}; font-size: 16px; margin: 5px 0;">Überschrift 2</h2>
        <h3 style="color: {st.session_state.color_h3}; font-size: 14px; margin: 5px 0;">Überschrift 3</h3>
        <p style="color: {st.session_state.color_main_text}; margin: 5px 0;">Dies ist Haupttext mit normaler Formatierung.</p>
        <p style="color: {st.session_state.color_emphasized}; margin: 5px 0; font-style: italic;">Dies ist betonter Text.</p>
        <p style="color: {st.session_state.color_small}; font-size: 12px; margin: 5px 0;">Dies ist Kleintext/Metadaten.</p>
    </div>
    
    <div style="margin-top: 10px;">
        <button style="background-color: {st.session_state.color_button}; color: white; border: none; padding: 8px 16px; border-radius: 5px; margin-right: 5px;">
            Button Normal
        </button>
        <button style="background-color: {st.session_state.color_button_hover}; color: white; border: none; padding: 8px 16px; border-radius: 5px;">
            Button Hover
        </button>
    </div>
    """, unsafe_allow_html=True)


def get_current_color_config() -> ColorConfig:
    """
    Gibt die aktuelle ColorConfig aus dem Session State zurück
    
    Returns:
        ColorConfig mit den aktuellen Farb-Einstellungen
    """
    _initialize_color_session_state()  # Sicherstellen, dass alle Keys existieren
    return ColorConfig.from_session_state(st.session_state)


def update_button_colors():
    """
    Aktualisiert die CSS-Button-Farben basierend auf dem Session State
    Muss nach render_color_customizer() aufgerufen werden
    """
    st.markdown(f"""
        <style>
        .stButton>button {{
            background-color: {st.session_state.get('color_button', '#43AE61')} !important;
        }}
        .stButton>button:hover {{
            background-color: {st.session_state.get('color_button_hover', '#45BA7F')} !important;
        }}
        </style>
    """, unsafe_allow_html=True)
