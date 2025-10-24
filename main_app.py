"""
VerumVita® Dokumenten-Suite
Hauptnavigation für alle Anwendungen
"""

import streamlit as st
import os
from dotenv import load_dotenv
from datetime import datetime
import markdown
from color_customizer_ui import render_color_customizer, get_current_color_config, update_button_colors
from company_customizer_ui import render_company_customizer, get_current_company_config

# Seitenkonfiguration
st.set_page_config(
    page_title="VerumVita® Dokumenten-Suite",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS für VerumVita Design
st.markdown("""
    <style>
    .main {
        background-color: #ffffff;
    }
    .stButton>button {
        background-color: #43AE61;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 10px 24px;
        font-size: 16px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #45BA7F;
    }
    h1 {
        color: #43AE61;
    }
    h2 {
        color: #5D646C;
    }
    .app-card {
        background-color: #f8f9fa;
        border: 2px solid #43AE61;
        border-radius: 10px;
        padding: 30px;
        margin: 20px 0;
        text-align: center;
    }
    .app-card h3 {
        color: #43AE61;
        margin-bottom: 15px;
    }
    .app-card p {
        color: #5D646C;
        margin-bottom: 20px;
    }
    .success-box {
        background-color: #43AE61;
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Session State für App-Auswahl
if 'selected_app' not in st.session_state:
    st.session_state.selected_app = "home"

# Sidebar Navigation
with st.sidebar:
    st.markdown("# 🌟 VerumVita®")
    st.markdown("**Dokumenten-Suite**")
    st.markdown("---")
    
    st.markdown("### 🚀 Navigation")
    
    if st.button("🏠 Startseite", use_container_width=True, type="primary" if st.session_state.selected_app == "home" else "secondary"):
        st.session_state.selected_app = "home"
        st.rerun()
    
    if st.button("📄 Angebots-Generator", use_container_width=True, type="primary" if st.session_state.selected_app == "angebots_generator" else "secondary"):
        st.session_state.selected_app = "angebots_generator"
        st.rerun()
    
    if st.button("📝 Markdown Konverter", use_container_width=True, type="primary" if st.session_state.selected_app == "markdown_converter" else "secondary"):
        st.session_state.selected_app = "markdown_converter"
        st.rerun()
    
    if st.button("📜 Impressum", use_container_width=True, type="secondary"):
        # Öffne die Impressum-Seite (Streamlit Pages)
        st.switch_page("pages/Impressum.py")
    
    st.markdown("---")
    
    # Farb-Customizer und Company-Customizer (nur wenn nicht auf Startseite)
    if st.session_state.selected_app != "home":
        render_color_customizer()
        st.markdown("---")
        render_company_customizer()
        st.markdown("---")
    
    st.markdown("### ℹ️ Über")
    st.markdown("**VerumVita®**  \nDokumenten-Suite")
    st.markdown("Version 1.0")
    st.markdown("© 2025 VerumVita®")
    st.markdown("---")
    st.markdown("📧 info@verumvita.de")
    st.markdown("🌐 www.verumvita.de")

# Button-Farben aus Session State aktualisieren
update_button_colors()

# Hauptinhalt basierend auf Auswahl
if st.session_state.selected_app == "home":
    # Startseite
    st.title("🌟 VerumVita® Dokumenten-Suite")
    st.markdown("### Professionelle Dokumentenerstellung mit KI-Unterstützung")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="app-card">
            <h3>📄 Angebots-Generator</h3>
            <p>KI-gestützte Erstellung professioneller Angebote mit Web-Scraping und automatischer Bildgenerierung</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Angebots-Generator öffnen", key="open_angebots", use_container_width=True):
            st.session_state.selected_app = "angebots_generator"
            st.rerun()
        
        with st.expander("ℹ️ Features"):
            st.markdown("""
            - 🌐 Automatisches Web-Scraping
            - 🤖 KI-gestützte Textgenerierung
            - 🎨 Automatische Bildgenerierung
            - 📊 Professional PDF & Word Export
            - 💼 VerumVita® Corporate Design
            """)
    
    with col2:
        st.markdown("""
        <div class="app-card">
            <h3>📝 Markdown Konverter</h3>
            <p>Konvertieren Sie Markdown-Text in professionell formatierte PDF- und Word-Dokumente</p>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Markdown Konverter öffnen", key="open_markdown", use_container_width=True):
            st.session_state.selected_app = "markdown_converter"
            st.rerun()
        
        with st.expander("ℹ️ Features"):
            st.markdown("""
            - 📝 Vollständiges Markdown-Parsing
            - 👁️ Live-Vorschau
            - 📄 PDF & Word Export
            - 🎨 Syntax-Highlighting für Code
            - 📊 Tabellen & Listen Support
            """)
    
    st.markdown("---")
    
    st.markdown("### 🚀 Quick Start")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Angebots-Generator:**
        1. URL der Kundenwebsite eingeben
        2. Kundenanfrage beschreiben
        3. KI generiert professionelles Angebot
        4. PDF & Word herunterladen
        """)
    
    with col2:
        st.markdown("""
        **Markdown Konverter:**
        1. Markdown-Text eingeben oder Beispiel laden
        2. Live-Vorschau prüfen
        3. Dokumente erstellen
        4. PDF & Word herunterladen
        """)
    
    st.markdown("---")
    
    st.info("💡 **Tipp:** Nutzen Sie die Navigation in der Seitenleiste, um zwischen den Anwendungen zu wechseln.")

elif st.session_state.selected_app == "angebots_generator":
    # Importiere und führe die Angebots-Generator-Logik aus
    from web_scraper import WebScraper
    from gemini_service import GeminiService
    from pdf_generator import PDFGenerator
    from docx_generator import DocxGenerator
    import tempfile
    
    load_dotenv()
    
    # Hier kommt die Angebots-Generator-Logik (aus app.py)
    # Initialisierung von session_state für persistente Downloads
    if 'pdf_data' not in st.session_state:
        st.session_state.pdf_data = None
    if 'docx_data' not in st.session_state:
        st.session_state.docx_data = None
    if 'pdf_filename' not in st.session_state:
        st.session_state.pdf_filename = None
    if 'docx_filename' not in st.session_state:
        st.session_state.docx_filename = None
    if 'offer_summary' not in st.session_state:
        st.session_state.offer_summary = None
    
    # Header
    st.title("📄 VerumVita® Angebots-Generator")
    st.markdown("### Professionelle Angebotsbeschreibungen erstellen mit KI-Unterstützung")
    st.info("ℹ️ Erstellt kompakte Angebotsbeschreibungen (1-2 Seiten) mit Markdown-Formatierung für bessere Lesbarkeit")
    
    # Sidebar für Einstellungen (additional sidebar content)
    with st.sidebar:
        st.markdown("---")
        st.markdown("### ⚙️ Einstellungen")
        
        # API Key Überprüfung
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            st.error("⚠️ Kein API-Key gefunden!")
            st.info("Bitte erstellen Sie eine `.env` Datei mit Ihrem GEMINI_API_KEY")
        else:
            st.success("✅ API-Key geladen")
        
        st.markdown("---")
        
        # Optionen für Bildgenerierung
        generate_image = st.checkbox("Titelbild generieren", value=True)
        
        if generate_image:
            image_style = st.selectbox(
                "Bildstil",
                ["Professionell/Business", "Minimalistisch", "Modern", "Kreativ"]
            )
    
    # Hauptbereich
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 📝 Kundenanfrage")
        customer_request = st.text_area(
            "Fügen Sie hier die Anfrage des Kunden ein (z.B. E-Mail-Text):",
            height=200,
            placeholder="Beispiel: Wir suchen einen Dienstleister für..."
        )
        
        st.markdown("### 🌐 Website-Informationen")
        client_url = st.text_input(
            "Website des Auftraggebers:",
            placeholder="https://beispiel-auftraggeber.de"
        )
        
        contractor_url = st.text_input(
            "Website von VerumVita® (Auftragnehmer):",
            value="https://verumvita.de",
            placeholder="https://verumvita.de"
        )
    
    with col2:
        st.markdown("### ⚙️ Angebots-Details")
        
        contact_person = st.text_input(
            "Ansprechpartner beim Auftraggeber:",
            placeholder="Herr/Frau Mustermann"
        )
        
        project_title = st.text_input(
            "Projekttitel/Betreff:",
            placeholder="z.B. Beratungsleistungen im Bereich..."
        )
        
        validity_days = st.number_input(
            "Angebotsgültigkeit (Tage):",
            min_value=7,
            max_value=90,
            value=30
        )
    
    st.markdown("---")
    
    # Anzeige der vorherigen Downloads (falls vorhanden)
    if st.session_state.pdf_data is not None and st.session_state.docx_data is not None:
        st.markdown("""
            <div class="success-box">
                <h3>🎉 Angebotsbeschreibung verfügbar!</h3>
                <p>Ihre professionelle Angebotsbeschreibung (1-2 Seiten) steht zum Download bereit.</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Preview des Angebots
        if st.session_state.offer_summary:
            with st.expander("📋 Angebotsbeschreibung (Vorschau) anzeigen"):
                st.markdown(st.session_state.offer_summary)
        
        # Download Buttons mit gespeicherten Daten
        col_pdf, col_word = st.columns(2)
        
        with col_pdf:
            st.download_button(
                label="📥 Als PDF herunterladen",
                data=st.session_state.pdf_data,
                file_name=st.session_state.pdf_filename,
                mime="application/pdf",
                use_container_width=True,
                key="pdf_download_persistent"
            )
        
        with col_word:
            st.download_button(
                label="📥 Als Word herunterladen",
                data=st.session_state.docx_data,
                file_name=st.session_state.docx_filename,
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True,
                key="word_download_persistent"
            )
        
        st.info("💡 Die Download-Buttons bleiben verfügbar, bis Sie ein neues Angebot erstellen.")
        st.markdown("---")
    
    # Generieren Button
    if st.button("🚀 Angebot generieren", use_container_width=True):
        # Vorherige Downloads zurücksetzen
        st.session_state.pdf_data = None
        st.session_state.docx_data = None
        st.session_state.pdf_filename = None
        st.session_state.docx_filename = None
        st.session_state.offer_summary = None
        
        if not customer_request:
            st.error("Bitte geben Sie eine Kundenanfrage ein!")
        elif not client_url or not contractor_url:
            st.error("Bitte geben Sie beide Website-URLs ein!")
        elif not api_key:
            st.error("API-Key fehlt! Bitte überprüfen Sie Ihre .env Datei.")
        else:
            # Progress anzeigen
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                # Schritt 1: Websites analysieren
                status_text.text("🔍 Analysiere Websites...")
                progress_bar.progress(20)
                
                scraper = WebScraper()
                client_info = scraper.scrape_website(client_url)
                contractor_info = scraper.scrape_website(contractor_url)
                
                # Schritt 2: Angebot mit Gemini erstellen
                status_text.text("🤖 Erstelle Angebotsbeschreibung mit KI...")
                progress_bar.progress(40)
                
                gemini_service = GeminiService(api_key)
                offer_content = gemini_service.generate_offer(
                    customer_request=customer_request,
                    client_info=client_info,
                    contractor_info=contractor_info,
                    project_title=project_title,
                    contact_person=contact_person
                )
                
                # Schritt 3: Bild generieren (optional)
                generated_image_path = None
                if generate_image:
                    status_text.text("🎨 Generiere Titelbild...")
                    progress_bar.progress(60)
                    
                    generated_image_path = gemini_service.generate_image(
                        project_title=project_title,
                        style=image_style
                    )
                
                # Schritt 4: PDF und Word erstellen
                status_text.text("📄 Erstelle Dokumente (PDF & Word)...")
                progress_bar.progress(80)
                
                # Farb- und Firmendaten-Konfiguration aus Session State holen
                color_config = get_current_color_config()
                company_config = get_current_company_config()
                
                # PDF erstellen
                pdf_generator = PDFGenerator(color_config, company_config)
                pdf_path = pdf_generator.create_offer_pdf(
                    offer_content=offer_content,
                    project_title=project_title,
                    contact_person=contact_person,
                    validity_days=validity_days,
                    image_path=generated_image_path
                )
                
                # Word-Dokument erstellen
                docx_generator = DocxGenerator(color_config, company_config)
                docx_path = docx_generator.create_offer_docx(
                    offer_content=offer_content,
                    project_title=project_title,
                    contact_person=contact_person,
                    validity_days=validity_days,
                    image_path=generated_image_path
                )
                
                # Schritt 5: Fertig
                progress_bar.progress(100)
                status_text.text("✅ Angebote erfolgreich erstellt!")
                
                # Dateien lesen und in session_state speichern
                with open(pdf_path, "rb") as pdf_file:
                    st.session_state.pdf_data = pdf_file.read()
                
                with open(docx_path, "rb") as docx_file:
                    st.session_state.docx_data = docx_file.read()
                
                # Dateinamen speichern
                st.session_state.pdf_filename = f"Angebotsbeschreibung_VerumVita_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
                st.session_state.docx_filename = f"Angebotsbeschreibung_VerumVita_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
                
                # Zusammenfassung speichern
                st.session_state.offer_summary = offer_content.get('summary', '')
                
                # Cleanup temporärer Dateien
                if os.path.exists(pdf_path):
                    os.remove(pdf_path)
                if os.path.exists(docx_path):
                    os.remove(docx_path)
                if generated_image_path and os.path.exists(generated_image_path):
                    os.remove(generated_image_path)
                
                # Seite neu laden, um Downloads anzuzeigen
                st.rerun()
                    
            except Exception as e:
                st.error(f"❌ Fehler bei der Angebotserstellung: {str(e)}")
                st.exception(e)

elif st.session_state.selected_app == "markdown_converter":
    # Importiere die Markdown-Konverter-Module
    from markdown_pdf_generator import create_pdf_from_markdown
    from markdown_docx_generator import create_docx_from_markdown
    
    # Hier kommt die Markdown-Konverter-Logik (aus markdown_converter_app.py)
    # Wird im nächsten Schritt implementiert
    st.title("📝 VerumVita® Markdown Konverter")
    st.markdown("### Konvertieren Sie Markdown in professionelle Dokumente")
    
    # Beispiel-Markdown-Texte
    EXAMPLE_TEXTS = {
        "Einfaches Beispiel": """# Beispieldokument

## Einleitung
Dies ist ein **einfaches Beispiel** für Markdown-Formatierung.

## Features
- Überschriften
- **Fettgedruckter** Text
- *Kursiver* Text
- Listen

## Code-Beispiel
```python
def hello_world():
    print("Hello, World!")
```

## Fazit
Markdown ist *einfach* und **leistungsstark**!
""",
        "Projektbericht": """# Projektbericht Q4 2024

## Executive Summary
Das Projekt wurde erfolgreich abgeschlossen. Alle **Hauptziele** wurden erreicht.

## Projektziele
1. Implementierung der neuen Features
2. Performance-Optimierung
3. Dokumentation erstellen

## Ergebnisse
| Ziel | Status | Bemerkung |
|------|--------|-----------|
| Features | ✅ Erledigt | Alle geplanten Features implementiert |
| Performance | ✅ Erledigt | 40% Verbesserung erreicht |
| Dokumentation | ✅ Erledigt | Vollständig und aktuell |

## Nächste Schritte
- Deployment in Production
- User-Training durchführen
- Feedback sammeln

> **Wichtig:** Das Team hat hervorragende Arbeit geleistet!
"""
    }
    
    # Sidebar für Einstellungen
    with st.sidebar:
        st.markdown("---")
        st.markdown("### 📋 Beispiele")
        
        if st.button("📄 Einfaches Beispiel laden", use_container_width=True):
            st.session_state.markdown_text = EXAMPLE_TEXTS["Einfaches Beispiel"]
            st.rerun()
        
        if st.button("📊 Projektbericht laden", use_container_width=True):
            st.session_state.markdown_text = EXAMPLE_TEXTS["Projektbericht"]
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📖 Markdown-Hilfe")
        
        with st.expander("🎨 Formatierung"):
            st.markdown("""
            **Fett:** `**text**`  
            *Kursiv:* `*text*`  
            ~~Durchgestrichen:~~ `~~text~~`
            """)
        
        with st.expander("📝 Listen"):
            st.markdown("""
            - Aufzählung  
            1. Nummerierung
            """)
        
        with st.expander("💻 Code"):
            st.markdown("""
            Inline: `` `code` ``  
            Block: ` ```python `
            """)
    
    # Initialisiere session state
    if 'markdown_text' not in st.session_state:
        st.session_state.markdown_text = ""
    
    # Hauptbereich
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### ✍️ Markdown Eingabe")
        markdown_input = st.text_area(
            "Markdown-Text eingeben:",
            value=st.session_state.markdown_text,
            height=400,
            placeholder="# Überschrift\n\nIhr **Markdown**-Text hier..."
        )
        
        st.session_state.markdown_text = markdown_input
        
        # Metadaten
        st.markdown("### 📋 Dokument-Informationen")
        doc_title = st.text_input("Titel (optional):", placeholder="Wird aus erster Überschrift generiert")
        doc_author = st.text_input("Autor:", value="VerumVita®", placeholder="Ihr Name")
    
    with col2:
        st.markdown("### 👁️ Live-Vorschau")
        if markdown_input:
            # HTML-Vorschau
            html_preview = markdown.markdown(
                markdown_input,
                extensions=['tables', 'fenced_code', 'codehilite']
            )
            st.markdown(html_preview, unsafe_allow_html=True)
        else:
            st.info("Geben Sie Markdown-Text ein, um eine Vorschau zu sehen.")
    
    st.markdown("---")
    
    # Dokumente erstellen
    if st.button("🚀 Dokumente erstellen (PDF & Word)", use_container_width=True):
        if not markdown_input:
            st.error("Bitte geben Sie Markdown-Text ein!")
        else:
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                # Farb- und Firmendaten-Konfiguration aus Session State holen
                color_config = get_current_color_config()
                company_config = get_current_company_config()
                
                # PDF erstellen
                status_text.text("📄 Erstelle PDF...")
                progress_bar.progress(50)
                
                pdf_path = create_pdf_from_markdown(
                    markdown_text=markdown_input,
                    title=doc_title if doc_title else None,
                    author=doc_author,
                    color_config=color_config,
                    company_config=company_config
                )
                
                # Word erstellen
                status_text.text("📝 Erstelle Word-Dokument...")
                progress_bar.progress(75)
                
                docx_path = create_docx_from_markdown(
                    markdown_text=markdown_input,
                    title=doc_title if doc_title else None,
                    author=doc_author,
                    color_config=color_config,
                    company_config=company_config
                )
                
                progress_bar.progress(100)
                status_text.text("✅ Dokumente erfolgreich erstellt!")
                
                # Dateien lesen
                with open(pdf_path, "rb") as pdf_file:
                    pdf_data = pdf_file.read()
                
                with open(docx_path, "rb") as docx_file:
                    docx_data = docx_file.read()
                
                # Downloads anbieten
                st.markdown("""
                    <div class="success-box">
                        <h3>🎉 Dokumente erstellt!</h3>
                        <p>Ihre Dokumente stehen zum Download bereit.</p>
                    </div>
                """, unsafe_allow_html=True)
                
                col_pdf, col_word = st.columns(2)
                
                with col_pdf:
                    st.download_button(
                        label="📥 PDF herunterladen",
                        data=pdf_data,
                        file_name=f"Dokument_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                
                with col_word:
                    st.download_button(
                        label="📥 Word herunterladen",
                        data=docx_data,
                        file_name=f"Dokument_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True
                    )
                
                # Cleanup
                if os.path.exists(pdf_path):
                    os.remove(pdf_path)
                if os.path.exists(docx_path):
                    os.remove(docx_path)
                    
            except Exception as e:
                st.error(f"❌ Fehler bei der Dokumentenerstellung: {str(e)}")
                st.exception(e)
