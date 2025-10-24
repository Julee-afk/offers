import streamlit as st
import os
from dotenv import load_dotenv
from web_scraper import WebScraper
from gemini_service import GeminiService
from pdf_generator import PDFGenerator
from docx_generator import DocxGenerator
import tempfile
from datetime import datetime

# Laden der Umgebungsvariablen
load_dotenv()

# Seitenkonfiguration
st.set_page_config(
    page_title="VerumVita® Angebots-Generator",
    page_icon="📄",
    layout="wide"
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
    .success-box {
        background-color: #43AE61;
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
    }
    </style>
""", unsafe_allow_html=True)

def main():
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
    
    # Sidebar für Einstellungen
    with st.sidebar:
        st.markdown("---")
        st.markdown("### Einstellungen")
        
        # API Key Überprüfung
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            st.error("⚠️ Kein API-Key gefunden!")
            st.info("Bitte erstellen Sie eine `.env` Datei mit Ihrem GEMINI_API_KEY")
            st.stop()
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
            return
        
        if not client_url or not contractor_url:
            st.error("Bitte geben Sie beide Website-URLs ein!")
            return
        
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
            
            # PDF erstellen
            pdf_generator = PDFGenerator()
            pdf_path = pdf_generator.create_offer_pdf(
                offer_content=offer_content,
                project_title=project_title,
                contact_person=contact_person,
                validity_days=validity_days,
                image_path=generated_image_path
            )
            
            # Word-Dokument erstellen
            docx_generator = DocxGenerator()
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

if __name__ == "__main__":
    main()
