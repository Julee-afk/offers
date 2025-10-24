"""
Impressum-Seite für VerumVita® Dokumenten-Suite
Open Source Projekt von Julian Jaschinger
"""

import streamlit as st

# Seitenkonfiguration
st.set_page_config(
    page_title="Impressum - VerumVita® Dokumenten-Suite",
    page_icon="📜",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #ffffff;
    }
    .impressum-section {
        background-color: #f8f9fa;
        border-left: 4px solid #43AE61;
        padding: 20px;
        margin: 20px 0;
        border-radius: 5px;
    }
    .project-link {
        background-color: #43AE61;
        color: white;
        padding: 10px 20px;
        border-radius: 5px;
        text-decoration: none;
        display: inline-block;
        margin: 10px 10px 10px 0;
    }
    .project-link:hover {
        background-color: #45BA7F;
        color: white;
        text-decoration: none;
    }
    h1 {
        color: #43AE61;
    }
    h2 {
        color: #5D646C;
        margin-top: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# Hauptinhalt
st.title("📜 Impressum")
st.markdown("---")

# Entwickler-Info
st.markdown("""
<div class="impressum-section">
    <h2>👨‍💻 Entwickler</h2>
    <p><strong>Julian Jaschinger</strong></p>
    <p>Software-Entwickler & Creator</p>
</div>
""", unsafe_allow_html=True)

# Über das Projekt
st.markdown("""
<div class="impressum-section">
    <h2>📖 Über dieses Projekt</h2>
    <p>
        Die <strong>VerumVita® Dokumenten-Suite</strong> ist ein Open-Source-Projekt für die 
        professionelle Erstellung von Dokumenten mit KI-Unterstützung.
    </p>
    <p>
        Dieses Tool wurde entwickelt, um die Erstellung von Angeboten, Berichten und anderen 
        geschäftlichen Dokumenten zu vereinfachen und zu beschleunigen. Es kombiniert moderne 
        KI-Technologie mit professionellem Design.
    </p>
</div>
""", unsafe_allow_html=True)

# Projekte & Links
st.markdown("""
<div class="impressum-section">
    <h2>🌐 Projekte & Links</h2>
    <p>Weitere Projekte und Informationen:</p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <a href="https://verumvita.de" target="_blank" class="project-link">
        🌐 VerumVita®
    </a>
    """, unsafe_allow_html=True)
    st.markdown("**VerumVita® - Hauptwebsite**  \nOffizielle Website von VerumVita®")

with col2:
    st.markdown("""
    <a href="https://github.com/Julee-afk/offers" target="_blank" class="project-link">
        💻 GitHub Repository
    </a>
    """, unsafe_allow_html=True)
    st.markdown("**Source Code**  \nQuellcode auf GitHub")

with col3:
    st.markdown("""
    <a href="mailto:info@verumvita.de" class="project-link">
        📧 Kontakt
    </a>
    """, unsafe_allow_html=True)
    st.markdown("**E-Mail Support**  \nFragen & Feedback")

st.markdown("---")

# Lizenz
st.markdown("""
<div class="impressum-section">
    <h2>⚖️ Lizenz</h2>
    <p>
        <strong>MIT License</strong>
    </p>
    <p>
        Diese Software ist Open Source und kann frei verwendet, modifiziert und weitergegeben werden.
        Die Software wird "as-is" ohne jegliche Garantie bereitgestellt.
    </p>
</div>
""", unsafe_allow_html=True)

# Technologie-Stack
st.markdown("""
<div class="impressum-section">
    <h2>🛠️ Technologie-Stack</h2>
    <p>Dieses Projekt nutzt folgende Technologien:</p>
    <ul>
        <li><strong>Streamlit</strong> - Web-Framework für Python</li>
        <li><strong>Google Gemini API</strong> - KI-gestützte Textgenerierung</li>
        <li><strong>ReportLab</strong> - PDF-Generierung</li>
        <li><strong>python-docx</strong> - Word-Dokument-Generierung</li>
        <li><strong>Beautiful Soup</strong> - Web-Scraping</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# Support & Hilfe
st.markdown("""
<div class="impressum-section">
    <h2>💬 Support & Hilfe</h2>
    <p>
        Bei Fragen, Problemen oder Feature-Wünschen:
    </p>
    <ul>
        <li><strong>GitHub Issues:</strong> <a href="https://github.com/Julee-afk/offers/issues" target="_blank">Issues melden</a></li>
        <li><strong>E-Mail:</strong> info@verumvita.de</li>
        <li><strong>Dokumentation:</strong> README.md im Repository</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# Disclaimer
st.markdown("""
<div class="impressum-section">
    <h2>⚠️ Disclaimer</h2>
    <p>
        Dieses Tool wird "as-is" bereitgestellt. Der Entwickler übernimmt keine Garantie für die 
        Vollständigkeit, Richtigkeit oder Eignung der generierten Inhalte für einen bestimmten Zweck.
    </p>
    <p>
        Die generierten Dokumente sollten immer von einem Menschen überprüft und bei Bedarf 
        angepasst werden, bevor sie verwendet werden.
    </p>
    <p>
        Die Verwendung von KI-generierten Inhalten erfolgt auf eigene Verantwortung.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Footer
st.markdown("""
<div style='text-align: center; color: #939BA0; padding: 20px;'>
    <p>© 2025 Julian Jaschinger | VerumVita® Dokumenten-Suite</p>
    <p>Version 2.3.0 | Open Source | MIT License</p>
</div>
""", unsafe_allow_html=True)
