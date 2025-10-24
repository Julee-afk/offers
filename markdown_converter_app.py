"""
Streamlit-Anwendung für Markdown-zu-PDF/Word-Konvertierung
Modulare Funktionalität mit VerumVita® Corporate Design
"""

import streamlit as st
import os
from datetime import datetime
import markdown

from markdown_pdf_generator import create_pdf_from_markdown
from markdown_docx_generator import create_docx_from_markdown


# Seitenkonfiguration
st.set_page_config(
    page_title="VerumVita® Markdown Konverter",
    page_icon="📝",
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
    .preview-box {
        border: 2px solid #43AE61;
        border-radius: 10px;
        padding: 20px;
        background-color: #f9f9f9;
        max-height: 600px;
        overflow-y: auto;
    }
    .code-block {
        background-color: #f5f5f5;
        border-left: 3px solid #43AE61;
        padding: 10px;
        font-family: monospace;
    }
    </style>
""", unsafe_allow_html=True)

# Beispiel-Markdown
EXAMPLE_MARKDOWN = """# Hauptüberschrift
Dies ist ein Beispiel-Dokument mit verschiedenen **Markdown-Elementen**.

## Unterüberschrift
Markdown ermöglicht die einfache Formatierung von Texten mit *kursiver* und **fetter** Schrift.

### Listen
Ungeordnete Liste:
- Erster Punkt
- Zweiter Punkt
  - Verschachtelter Punkt
  - Noch ein verschachtelter Punkt
- Dritter Punkt

Geordnete Liste:
1. Erster Schritt
2. Zweiter Schritt
3. Dritter Schritt

### Code-Beispiele
Inline-Code: `print("Hello World")`

Code-Block:
```python
def greet(name):
    return f"Hallo, {name}!"

# Verwendung
message = greet("Welt")
print(message)
```

### Zitate
> "Die beste Zeit, einen Baum zu pflanzen, war vor zwanzig Jahren. Die zweitbeste Zeit ist jetzt."
> - Chinesisches Sprichwort

### Tabellen
| Spalte 1 | Spalte 2 | Spalte 3 |
|----------|----------|----------|
| Wert A   | Wert B   | Wert C   |
| Daten 1  | Daten 2  | Daten 3  |
| Info X   | Info Y   | Info Z   |

---

### Weitere Formatierungen
- **Fett**: Verwende `**Text**`
- *Kursiv*: Verwende `*Text*`
- `Code`: Verwende `` `Code` ``
- ~~Durchgestrichen~~: Verwende `~~Text~~`

### Links
Weitere Informationen finden Sie auf [VerumVita Website](https://verumvita.de).
"""


def main():
    # Initialisierung von session_state
    if 'pdf_data' not in st.session_state:
        st.session_state.pdf_data = None
    if 'docx_data' not in st.session_state:
        st.session_state.docx_data = None
    if 'pdf_filename' not in st.session_state:
        st.session_state.pdf_filename = None
    if 'docx_filename' not in st.session_state:
        st.session_state.docx_filename = None
    if 'markdown_text' not in st.session_state:
        st.session_state.markdown_text = ""
    
    # Header
    st.title("📝 VerumVita® Markdown Konverter")
    st.markdown("### Konvertiere Markdown-Text in professionelle PDF- und Word-Dokumente")
    st.info("ℹ️ Geben Sie Ihren Markdown-Text ein (z.B. KI-generierte Inhalte) und konvertieren Sie ihn in strukturierte Dokumente mit VerumVita® Corporate Design")
    
    # Sidebar für Einstellungen
    with st.sidebar:
        st.markdown("---")
        st.markdown("### 📄 Dokumenten-Einstellungen")
        
        doc_title = st.text_input(
            "Dokumententitel (optional):",
            placeholder="Wird aus Markdown übernommen, falls leer"
        )
        
        doc_author = st.text_input(
            "Autor/Ersteller (optional):",
            placeholder="z.B. VerumVita Team"
        )
        
        st.markdown("---")
        st.markdown("### 💡 Unterstützte Markdown-Elemente")
        st.markdown("""
        - **Überschriften**: `# H1` bis `###### H6`
        - **Fett**: `**Text**`
        - **Kursiv**: `*Text*` oder `_Text_`
        - **Code**: `` `inline` `` oder ` ```block``` `
        - **Listen**: `- Item` oder `1. Item`
        - **Zitate**: `> Zitat`
        - **Tabellen**: Markdown-Tabellensyntax
        - **Links**: `[Text](URL)`
        - **Horizontale Linien**: `---`
        """)
        
        st.markdown("---")
        
        # Beispiel-Button
        if st.button("📋 Beispiel laden", use_container_width=True):
            st.session_state.markdown_text = EXAMPLE_MARKDOWN
            st.rerun()
    
    # Hauptbereich mit zwei Spalten
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### ✏️ Markdown-Eingabe")
        
        # Textarea für Markdown-Eingabe
        markdown_input = st.text_area(
            "Geben Sie hier Ihren Markdown-Text ein:",
            value=st.session_state.markdown_text,
            height=500,
            placeholder="# Überschrift\n\nIhr Text hier...",
            key="markdown_input_field"
        )
        
        # Aktualisiere session_state
        st.session_state.markdown_text = markdown_input
        
        # Zeichenzähler
        char_count = len(markdown_input)
        word_count = len(markdown_input.split())
        st.caption(f"📊 Zeichen: {char_count} | Wörter: {word_count}")
    
    with col2:
        st.markdown("### 👁️ Live-Vorschau")
        
        if markdown_input.strip():
            try:
                # Konvertiere Markdown zu HTML für Vorschau
                html_output = markdown.markdown(
                    markdown_input,
                    extensions=['tables', 'fenced_code', 'nl2br']
                )
                
                # Zeige Vorschau in einer Box
                st.markdown(
                    f'<div class="preview-box">{html_output}</div>',
                    unsafe_allow_html=True
                )
            except Exception as e:
                st.error(f"⚠️ Fehler bei der Vorschau: {str(e)}")
        else:
            st.info("👈 Geben Sie Markdown-Text ein, um eine Vorschau zu sehen")
    
    st.markdown("---")
    
    # Anzeige der vorherigen Downloads (falls vorhanden)
    if st.session_state.pdf_data is not None and st.session_state.docx_data is not None:
        st.markdown("""
            <div class="success-box">
                <h3>🎉 Dokumente erfolgreich erstellt!</h3>
                <p>Ihre Dokumente im VerumVita® Design stehen zum Download bereit.</p>
            </div>
        """, unsafe_allow_html=True)
        
        # Download Buttons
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
        
        st.info("💡 Die Download-Buttons bleiben verfügbar, bis Sie ein neues Dokument erstellen.")
        st.markdown("---")
    
    # Konvertieren-Button
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    
    with col_btn2:
        if st.button("🚀 Dokumente erstellen", use_container_width=True, type="primary"):
            # Vorherige Downloads zurücksetzen
            st.session_state.pdf_data = None
            st.session_state.docx_data = None
            st.session_state.pdf_filename = None
            st.session_state.docx_filename = None
            
            if not markdown_input.strip():
                st.error("⚠️ Bitte geben Sie Markdown-Text ein!")
                return
            
            # Progress anzeigen
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                # Schritt 1: PDF erstellen
                status_text.text("📄 Erstelle PDF-Dokument...")
                progress_bar.progress(30)
                
                pdf_path = create_pdf_from_markdown(
                    markdown_text=markdown_input,
                    title=doc_title if doc_title else None,
                    author=doc_author if doc_author else None
                )
                
                # Schritt 2: Word erstellen
                status_text.text("📝 Erstelle Word-Dokument...")
                progress_bar.progress(60)
                
                docx_path = create_docx_from_markdown(
                    markdown_text=markdown_input,
                    title=doc_title if doc_title else None,
                    author=doc_author if doc_author else None
                )
                
                # Schritt 3: Fertig
                progress_bar.progress(100)
                status_text.text("✅ Dokumente erfolgreich erstellt!")
                
                # Dateien lesen und in session_state speichern
                with open(pdf_path, "rb") as pdf_file:
                    st.session_state.pdf_data = pdf_file.read()
                
                with open(docx_path, "rb") as docx_file:
                    st.session_state.docx_data = docx_file.read()
                
                # Dateinamen speichern
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                st.session_state.pdf_filename = f"Markdown_Dokument_VerumVita_{timestamp}.pdf"
                st.session_state.docx_filename = f"Markdown_Dokument_VerumVita_{timestamp}.docx"
                
                # Cleanup temporärer Dateien
                if os.path.exists(pdf_path):
                    os.remove(pdf_path)
                if os.path.exists(docx_path):
                    os.remove(docx_path)
                
                # Seite neu laden, um Downloads anzuzeigen
                st.rerun()
                
            except Exception as e:
                st.error(f"❌ Fehler bei der Dokumenterstellung: {str(e)}")
                st.exception(e)
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style="text-align: center; color: #939BA0;">
            <p>© 2024 VerumVita® | Karmarschstr. 46, 30159 Hannover | info@verumvita.de | www.verumvita.de</p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
