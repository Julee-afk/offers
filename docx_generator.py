from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime
import tempfile
import os
from typing import Optional
from color_config import ColorConfig
from company_config import CompanyConfig

class DocxGenerator:
    """
    Professioneller Word-Generator für VerumVita® Angebotsbeschreibungen
    mit Corporate Design, strukturiertem Layout und Markdown-Support
    
    Features:
    - Word-Dokument im VerumVita® Corporate Design
    - Markdown-Parsing und Formatierung
    - Kompakte Beschreibungen (1-2 Seiten)
    - Vollständig editierbar für Nachbearbeitung
    """
    
    # VerumVita® Brand Colors (RGB)
    COLOR_PRIMARY_GREEN = RGBColor(67, 174, 97)      # #43AE61
    COLOR_SECONDARY_GREEN = RGBColor(69, 186, 127)   # #45BA7F
    COLOR_PRIMARY_GRAY = RGBColor(93, 100, 108)      # #5D646C
    COLOR_SECONDARY_GRAY = RGBColor(147, 155, 160)   # #939BA0
    COLOR_ACCENT_PURPLE = RGBColor(146, 3, 182)      # #9203B6
    COLOR_WHITE = RGBColor(255, 255, 255)
    
    def __init__(self, color_config: Optional[ColorConfig] = None, company_config: Optional[CompanyConfig] = None):
        """
        Initialisiert den Word-Generator
        
        Args:
            color_config: Optionale Farb-Konfiguration. Falls None, werden VerumVita Standard-Farben verwendet.
            company_config: Optionale Firmendaten-Konfiguration. Falls None, werden VerumVita Standard-Daten verwendet.
        """
        self.font_name = 'Oswald'
        self.color_config = color_config if color_config is not None else ColorConfig.get_default()
        self.company_config = company_config if company_config is not None else CompanyConfig.get_default()
        
        # RGB-Farben aus Config
        rgb_colors = self.color_config.to_rgb_dict()
        self.COLOR_PRIMARY_GREEN = RGBColor(*rgb_colors['heading_1'])
        self.COLOR_SECONDARY_GREEN = RGBColor(*rgb_colors['button_hover'])
        self.COLOR_PRIMARY_GRAY = RGBColor(*rgb_colors['main_text'])
        self.COLOR_SECONDARY_GRAY = RGBColor(*rgb_colors['emphasized_text'])
        self.COLOR_ACCENT_PURPLE = RGBColor(146, 3, 182)  # Bleibt fix
        self.COLOR_WHITE = RGBColor(255, 255, 255)
    
    def _add_header(self, doc):
        """Fügt Header mit VerumVita-Icons hinzu (mit grünem Hintergrund)"""
        section = doc.sections[0]
        header = section.header
        
        # Header-Tabelle für Layout mit grünem Hintergrund
        header_table = header.add_table(rows=1, cols=2, width=Inches(6.5))
        header_table.autofit = False
        
        # Hintergrund-Farbe aus Config (Hex ohne #)
        header_bg_hex = self.color_config.header_background.lstrip('#')
        
        for row in header_table.rows:
            for cell in row.cells:
                # Zell-Shading auf konfigurierte Farbe setzen
                shading_elm = OxmlElement('w:shd')
                shading_elm.set(qn('w:fill'), header_bg_hex)
                cell._element.get_or_add_tcPr().append(shading_elm)
                
                # Padding für besseren Abstand
                tc = cell._element
                tcPr = tc.get_or_add_tcPr()
                tcMar = OxmlElement('w:tcMar')
                for margin in ['top', 'left', 'bottom', 'right']:
                    node = OxmlElement(f'w:{margin}')
                    node.set(qn('w:w'), '100')  # Padding in Twips (100 = ca. 0.18cm)
                    node.set(qn('w:type'), 'dxa')
                    tcMar.append(node)
                tcPr.append(tcMar)
        
        # Linke Spalte: Icons
        left_cell = header_table.rows[0].cells[0]
        left_para = left_cell.paragraphs[0]
        left_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        
        # Versuche Icons einzufügen
        icons_path = os.path.join(os.path.dirname(__file__), 'public', 'icons.png')
        icons_added = False
        
        if os.path.exists(icons_path):
            try:
                # Icons dynamisch skalieren: Höhe 2.5cm, Breite proportional (3:1 Verhältnis = 7.5cm)
                # Original: 300x100px = 3:1 Verhältnis
                run = left_para.add_run()
                run.add_picture(icons_path, height=Cm(2.5))  # Höhe begrenzt, Breite automatisch
                icons_added = True
            except Exception as e:
                print(f"⚠ Konnte Icons nicht einfügen: {e}")
        
        # Fallback: Firmenname als Text (weiß auf grünem Hintergrund)
        if not icons_added:
            company_info = f"{self.company_config.company_name}"
            left_run = left_para.add_run(company_info)
            left_run.font.name = self.font_name
            left_run.font.size = Pt(14)
            left_run.font.bold = True
            left_run.font.color.rgb = self.COLOR_WHITE
        
        # Rechte Spalte: Adresse (weiß auf grünem Hintergrund)
        right_cell = header_table.rows[0].cells[1]
        right_para = right_cell.paragraphs[0]
        right_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        
        address_lines = [
            self.company_config.company_address,
            self.company_config.company_city,
            self.company_config.company_email
        ]
        
        for i, line in enumerate(address_lines):
            if i > 0:
                right_para.add_run('\n')
            run = right_para.add_run(line)
            run.font.name = self.font_name
            run.font.size = Pt(9)
            run.font.color.rgb = self.COLOR_WHITE  # Weiße Schrift auf grünem Hintergrund
        
        # Grüne Linie unter Header (verstärkt für bessere Abgrenzung)
        header.add_paragraph()
        self._add_horizontal_line(header.paragraphs[-1], self.COLOR_PRIMARY_GREEN)
    
    def _add_footer(self, doc):
        """Fügt Footer mit Kontaktdaten und grünem Hintergrund hinzu"""
        section = doc.sections[0]
        footer = section.footer
        
        # Footer-Tabelle mit grünem Hintergrund (wie Header)
        footer_table = footer.add_table(rows=1, cols=1, width=Inches(6.5))
        footer_table.autofit = False
        
        # Hintergrund-Farbe aus Config (Hex ohne #)
        footer_bg_hex = self.color_config.footer_background.lstrip('#')
        
        footer_cell = footer_table.rows[0].cells[0]
        shading_elm = OxmlElement('w:shd')
        shading_elm.set(qn('w:fill'), footer_bg_hex)
        footer_cell._element.get_or_add_tcPr().append(shading_elm)
        
        # Padding für Footer-Zelle
        tc = footer_cell._element
        tcPr = tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for margin in ['top', 'left', 'bottom', 'right']:
            node = OxmlElement(f'w:{margin}')
            node.set(qn('w:w'), '100')
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)
        
        # Kontaktinformationen (zentriert, weiß)
        contact_para = footer_cell.paragraphs[0]
        contact_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        footer_text = f"{self.company_config.company_name} | {self.company_config.company_address}, {self.company_config.company_city}"
        run1 = contact_para.add_run(footer_text)
        run1.font.name = self.font_name
        run1.font.size = Pt(8)
        run1.font.color.rgb = self.COLOR_WHITE
        
        contact_para.add_run('\n')
        
        footer_contact = f"{self.company_config.company_phone} | {self.company_config.company_email} | {self.company_config.company_web}"
        run2 = contact_para.add_run(footer_contact)
        run2.font.name = self.font_name
        run2.font.size = Pt(8)
        run2.font.color.rgb = self.COLOR_WHITE
        
        # Seitenzahl (rechtsbündig unter der Tabelle)
        page_para = footer.add_paragraph()
        page_para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        page_run = page_para.add_run("Seite ")
        page_run.font.name = self.font_name
        page_run.font.size = Pt(7)
        page_run.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        # Feld für Seitenzahl einfügen
        fldChar1 = OxmlElement('w:fldChar')
        fldChar1.set(qn('w:fldCharType'), 'begin')
        
        instrText = OxmlElement('w:instrText')
        instrText.set(qn('xml:space'), 'preserve')
        instrText.text = 'PAGE'
        
        fldChar2 = OxmlElement('w:fldChar')
        fldChar2.set(qn('w:fldCharType'), 'end')
        
        page_para._element.append(fldChar1)
        page_para._element.append(instrText)
        page_para._element.append(fldChar2)
    
    def _add_horizontal_line(self, paragraph, color):
        """Fügt eine horizontale Linie hinzu"""
        p = paragraph._element
        pPr = p.get_or_add_pPr()
        pBdr = OxmlElement('w:pBdr')
        
        bottom = OxmlElement('w:bottom')
        bottom.set(qn('w:val'), 'single')
        bottom.set(qn('w:sz'), '12')  # Dicke
        bottom.set(qn('w:space'), '1')
        
        # RGBColor ist ein Tupel (r, g, b), keine Klasse mit Attributen
        if isinstance(color, tuple):
            r, g, b = color
        else:
            r, g, b = color.r, color.g, color.b
        
        bottom.set(qn('w:color'), f"{r:02X}{g:02X}{b:02X}")
        
        pBdr.append(bottom)
        pPr.append(pBdr)
    
    def _parse_markdown_line(self, text):
        """
        Konvertiert einfaches Markdown in formatierte Runs
        
        Unterstützt:
        - **fett**
        - *kursiv*
        - _kursiv_
        
        Returns:
            Liste von (text, is_bold, is_italic) Tupeln
        """
        parts = []
        current_text = ""
        i = 0
        
        while i < len(text):
            # Check für **fett**
            if i < len(text) - 1 and text[i:i+2] == '**':
                if current_text:
                    parts.append((current_text, False, False))
                    current_text = ""
                
                # Finde Ende des fetten Textes
                end = text.find('**', i + 2)
                if end != -1:
                    parts.append((text[i+2:end], True, False))
                    i = end + 2
                    continue
            
            # Check für *kursiv* oder _kursiv_
            elif text[i] in ['*', '_']:
                marker = text[i]
                if current_text:
                    parts.append((current_text, False, False))
                    current_text = ""
                
                # Finde Ende des kursiven Textes
                end = text.find(marker, i + 1)
                if end != -1:
                    parts.append((text[i+1:end], False, True))
                    i = end + 1
                    continue
            
            current_text += text[i]
            i += 1
        
        if current_text:
            parts.append((current_text, False, False))
        
        return parts
    
    def _add_formatted_paragraph(self, doc, text, style='Normal', color=None):
        """
        Fügt einen formatierten Absatz mit Markdown-Support hinzu
        """
        paragraph = doc.add_paragraph()
        
        # Stil setzen basierend auf Parameter
        if style == 'Heading1':
            paragraph.style = 'Heading 1'
            if not color:
                color = self.COLOR_PRIMARY_GREEN
        elif style == 'Heading2':
            paragraph.style = 'Heading 2'
            if not color:
                color = self.COLOR_PRIMARY_GREEN
        elif style == 'Heading3':
            paragraph.style = 'Heading 3'
            if not color:
                color = self.COLOR_PRIMARY_GREEN
        
        # Text mit Markdown parsen und formatieren
        parts = self._parse_markdown_line(text)
        
        for part_text, is_bold, is_italic in parts:
            run = paragraph.add_run(part_text)
            run.font.name = self.font_name
            run.font.bold = is_bold
            run.font.italic = is_italic
            
            if color:
                run.font.color.rgb = color
        
        return paragraph
    
    def _add_markdown_content(self, doc, markdown_text):
        """
        Fügt Markdown-formatierten Text zum Dokument hinzu
        """
        if not markdown_text:
            return
        
        lines = markdown_text.split('\n')
        
        for line in lines:
            line = line.strip()
            
            if not line:
                continue
            
            # Überschriften
            if line.startswith('### '):
                self._add_formatted_paragraph(doc, line[4:], 'Heading3')
            elif line.startswith('## '):
                self._add_formatted_paragraph(doc, line[3:], 'Heading2')
            elif line.startswith('# '):
                self._add_formatted_paragraph(doc, line[2:], 'Heading1')
            # Bullet-Point
            elif line.startswith('• ') or line.startswith('- '):
                para = doc.add_paragraph(style='List Bullet')
                parts = self._parse_markdown_line(line[2:])
                for part_text, is_bold, is_italic in parts:
                    run = para.add_run(part_text)
                    run.font.bold = is_bold
                    run.font.italic = is_italic
                    run.font.color.rgb = self.COLOR_PRIMARY_GRAY
            # Betonter Text (beginnt mit *)
            elif line.startswith('*') and not line.startswith('**'):
                para = self._add_formatted_paragraph(doc, line[1:].strip(), 'Normal', self.COLOR_SECONDARY_GRAY)
                for run in para.runs:
                    run.font.italic = True
            # Betonter Text (beginnt mit _)
            elif line.startswith('_') and not line.startswith('__'):
                para = self._add_formatted_paragraph(doc, line[1:].strip(), 'Normal', self.COLOR_SECONDARY_GRAY)
                for run in para.runs:
                    run.font.italic = True
            # Normaler Text
            else:
                self._add_formatted_paragraph(doc, line, 'Normal', self.COLOR_PRIMARY_GRAY)
    
    def create_offer_docx(self, offer_content, project_title, contact_person, 
                          validity_days, image_path=None):
        """
        Erstellt ein professionelles Angebots-Word-Dokument (Angebotsbeschreibung, max. 1-2 Seiten)
        
        Args:
            offer_content: Dictionary mit Angebotsinhalten (aus Gemini)
            project_title: Titel des Projekts
            contact_person: Ansprechpartner beim Kunden
            validity_days: Gültigkeit des Angebots in Tagen
            image_path: Pfad zum generierten Titelbild (optional)
            
        Returns:
            Pfad zum erstellten Word-Dokument
        """
        # Neues Dokument erstellen
        doc = Document()
        
        # Seitenränder setzen (top_margin erhöht für größeren Header)
        sections = doc.sections
        for section in sections:
            section.top_margin = Cm(4)  # Erhöht für größeren Header mit Icons
            section.bottom_margin = Cm(3.5)
            section.left_margin = Cm(2)
            section.right_margin = Cm(2)
        
        # Header und Footer hinzufügen
        self._add_header(doc)
        self._add_footer(doc)
        
        # Dokumenten-Info (nur Datum, keine Angebotsnummer)
        today = datetime.now()
        
        # Datum
        date_para = doc.add_paragraph()
        run3 = date_para.add_run("Datum: ")
        run3.font.name = self.font_name
        run3.font.bold = True
        run3.font.size = Pt(9)
        run3.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        run4 = date_para.add_run(today.strftime('%d.%m.%Y'))
        run4.font.name = self.font_name
        run4.font.size = Pt(9)
        run4.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        doc.add_paragraph()  # Leerzeile
        
        # Ansprechpartner
        if contact_person:
            contact_para = doc.add_paragraph()
            run5 = contact_para.add_run("An: ")
            run5.font.name = self.font_name
            run5.font.bold = True
            run5.font.color.rgb = self.COLOR_PRIMARY_GRAY
            
            run6 = contact_para.add_run(contact_person)
            run6.font.name = self.font_name
            run6.font.color.rgb = self.COLOR_PRIMARY_GRAY
            
            doc.add_paragraph()  # Leerzeile
        
        # Titel
        title_para = doc.add_paragraph()
        title_run = title_para.add_run(project_title)
        title_run.font.name = self.font_name
        title_run.font.size = Pt(24)
        title_run.font.bold = True
        title_run.font.color.rgb = self.COLOR_PRIMARY_GREEN
        
        doc.add_paragraph()  # Leerzeile
        
        # Titelbild (optional)
        if image_path and os.path.exists(image_path):
            try:
                doc.add_picture(image_path, width=Cm(14))
                doc.add_paragraph()  # Leerzeile
            except Exception as e:
                print(f"Warnung: Bild konnte nicht eingefügt werden: {e}")
        
        # Einleitung (mit Markdown-Support)
        introduction = offer_content.get('introduction', '')
        if introduction:
            self._add_markdown_content(doc, introduction)
            doc.add_paragraph()  # Leerzeile
        
        # Kernkompetenzen / Leistungen
        capabilities = offer_content.get('capabilities', [])
        if capabilities:
            heading = doc.add_paragraph()
            heading_run = heading.add_run("Unsere Leistungen für Sie")
            heading_run.font.name = self.font_name
            heading_run.font.size = Pt(16)
            heading_run.font.bold = True
            heading_run.font.color.rgb = self.COLOR_PRIMARY_GREEN
            
            for capability in capabilities:
                para = doc.add_paragraph(style='List Bullet')
                # Markdown für einzelne Einträge parsen
                parts = self._parse_markdown_line(capability)
                for part_text, is_bold, is_italic in parts:
                    run = para.add_run(part_text)
                    run.font.name = self.font_name
                    run.font.bold = is_bold
                    run.font.italic = is_italic
                    run.font.color.rgb = self.COLOR_PRIMARY_GRAY
            
            doc.add_paragraph()  # Leerzeile
        
        # Lösungsansatz (mit Markdown-Support)
        approach = offer_content.get('approach', '')
        if approach:
            self._add_markdown_content(doc, approach)
            doc.add_paragraph()  # Leerzeile
        
        # Investitionsrahmen (mit Markdown-Support)
        investment_range = offer_content.get('investment_range', '')
        if investment_range:
            self._add_markdown_content(doc, investment_range)
            doc.add_paragraph()  # Leerzeile
        
        # Call-to-Action / Nächste Schritte (mit Markdown-Support)
        call_to_action = offer_content.get('call_to_action', '')
        if call_to_action:
            self._add_markdown_content(doc, call_to_action)
            doc.add_paragraph()  # Leerzeile
        
        # Grußformel
        greeting_para = doc.add_paragraph()
        greeting_run = greeting_para.add_run("Mit freundlichen Grüßen")
        greeting_run.font.name = self.font_name
        greeting_run.font.color.rgb = self.COLOR_PRIMARY_GRAY
        
        doc.add_paragraph()  # Leerzeile für Unterschrift
        
        signature_para = doc.add_paragraph()
        signature_run = signature_para.add_run(self.company_config.company_name)
        signature_run.font.name = self.font_name
        signature_run.font.bold = True
        signature_run.font.color.rgb = self.COLOR_PRIMARY_GRAY
        
        # Temporäre Datei erstellen
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.docx')
        docx_path = temp_file.name
        temp_file.close()
        
        # Dokument speichern
        doc.save(docx_path)
        
        return docx_path
