"""
Markdown-zu-Word-Generator mit VerumVita® Corporate Design
Konvertiert geparste Markdown-Dokumente in professionelle Word-Dokumente
"""

from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime
import tempfile
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from docx.document import Document as DocumentType
else:
    DocumentType = None
    
from markdown_parser import ParsedElement, parse_markdown
from docx_generator import DocxGenerator
from color_config import ColorConfig
from company_config import CompanyConfig


class MarkdownDocxGenerator(DocxGenerator):
    """
    Spezialisierter Word-Generator für Markdown-Dokumente
    Erbt Design-Elemente vom Standard-DocxGenerator
    """
    
    def __init__(self, color_config: Optional[ColorConfig] = None, company_config: Optional[CompanyConfig] = None):
        super().__init__(color_config, company_config)
    
    def create_markdown_docx(self, markdown_text: str, title: Optional[str] = None,
                            author: Optional[str] = None) -> str:
        """
        Erstellt ein Word-Dokument aus Markdown-Text
        
        Args:
            markdown_text: Markdown-formatierter Text
            title: Optionaler Dokumententitel (überschreibt H1)
            author: Optionaler Autor/Ersteller
            
        Returns:
            Pfad zum erstellten Word-Dokument
        """
        # Parse Markdown
        parsed_doc = parse_markdown(markdown_text)
        
        # Neues Dokument erstellen
        doc = Document()
        
        # Seitenränder setzen
        sections = doc.sections
        for section in sections:
            section.top_margin = Cm(4)
            section.bottom_margin = Cm(3.5)
            section.left_margin = Cm(2)
            section.right_margin = Cm(2)
        
        # Header und Footer hinzufügen
        self._add_header(doc)
        self._add_footer(doc)
        
        # Datum
        today = datetime.now()
        date_para = doc.add_paragraph()
        run1 = date_para.add_run("Erstellt: ")
        run1.font.name = self.font_name
        run1.font.bold = True
        run1.font.size = Pt(9)
        run1.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        run2 = date_para.add_run(today.strftime('%d.%m.%Y'))
        run2.font.name = self.font_name
        run2.font.size = Pt(9)
        run2.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        doc.add_paragraph()  # Leerzeile
        
        # Titel
        doc_title = title or parsed_doc.title or "Dokument"
        title_para = doc.add_paragraph()
        title_run = title_para.add_run(doc_title)
        title_run.font.name = self.font_name
        title_run.font.size = Pt(24)
        title_run.font.bold = True
        title_run.font.color.rgb = self.COLOR_PRIMARY_GREEN
        
        # Autor (optional)
        if author:
            doc.add_paragraph()  # Leerzeile
            author_para = doc.add_paragraph()
            author_run = author_para.add_run(f"von {author}")
            author_run.font.name = self.font_name
            author_run.font.size = Pt(11)
            author_run.font.italic = True
            author_run.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        doc.add_paragraph()  # Leerzeile
        
        # Elemente hinzufügen
        for element in parsed_doc.elements:
            self._add_element_to_doc(doc, element)
        
        # Temporäre Datei erstellen
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.docx')
        docx_path = temp_file.name
        temp_file.close()
        
        # Dokument speichern
        doc.save(docx_path)
        
        return docx_path
    
    def _add_element_to_doc(self, doc, element: ParsedElement):
        """Fügt ein geparste Element zum Dokument hinzu"""
        
        if element.element_type == 'heading':
            self._add_heading_element(doc, element)
        
        elif element.element_type == 'paragraph':
            self._add_paragraph_element(doc, element)
        
        elif element.element_type == 'list':
            self._add_list_element(doc, element)
        
        elif element.element_type == 'code_block':
            self._add_code_block_element(doc, element)
        
        elif element.element_type == 'quote':
            self._add_quote_element(doc, element)
        
        elif element.element_type == 'hr':
            self._add_horizontal_rule_element(doc)
        
        elif element.element_type == 'table':
            self._add_table_element(doc, element)
    
    def _add_heading_element(self, doc, element: ParsedElement):
        """Fügt eine Überschrift hinzu"""
        level = element.level or 1
        
        para = doc.add_paragraph()
        
        # Style basierend auf Level
        size_map = {1: 24, 2: 16, 3: 13, 4: 11, 5: 11, 6: 11}
        font_size = size_map.get(level, 13)
        
        # Füge formatierten Content hinzu
        self._add_formatted_runs(para, element.content)
        
        # Formatiere Paragraph
        for run in para.runs:
            run.font.name = self.font_name
            run.font.size = Pt(font_size)
            run.font.bold = True
            run.font.color.rgb = self.COLOR_PRIMARY_GREEN
        
        doc.add_paragraph()  # Leerzeile nach Überschrift
    
    def _add_paragraph_element(self, doc, element: ParsedElement):
        """Fügt einen Absatz hinzu"""
        para = doc.add_paragraph()
        self._add_formatted_runs(para, element.content)
        
        # Formatiere Paragraph
        for run in para.runs:
            run.font.name = self.font_name
            run.font.size = Pt(11)
            run.font.color.rgb = self.COLOR_PRIMARY_GRAY
        
        doc.add_paragraph()  # Leerzeile
    
    def _add_list_element(self, doc, element: ParsedElement):
        """Fügt eine Liste hinzu"""
        is_ordered = element.metadata.get('ordered', False)
        
        for idx, item in enumerate(element.content):
            level = item['level']
            
            # Word-Listenstil verwenden
            if is_ordered:
                style = 'List Number'
            else:
                style = 'List Bullet'
            
            para = doc.add_paragraph(style=style)
            
            # Einrückung basierend auf Level
            para.paragraph_format.left_indent = Cm(level * 0.5)
            
            # Füge formatierten Content hinzu
            self._add_formatted_runs(para, item['content'])
            
            # Formatiere Runs
            for run in para.runs:
                run.font.name = self.font_name
                run.font.size = Pt(11)
                run.font.color.rgb = self.COLOR_PRIMARY_GRAY
        
        doc.add_paragraph()  # Leerzeile nach Liste
    
    def _add_code_block_element(self, doc, element: ParsedElement):
        """Fügt einen Code-Block hinzu"""
        code_text = element.content
        language = element.language or 'text'
        
        # Label für Code-Block
        label_para = doc.add_paragraph()
        label_run = label_para.add_run(f"Code ({language}):")
        label_run.font.name = self.font_name
        label_run.font.size = Pt(9)
        label_run.font.bold = True
        label_run.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        # Code-Block mit grauem Hintergrund
        code_para = doc.add_paragraph()
        code_run = code_para.add_run(code_text)
        code_run.font.name = 'Courier New'
        code_run.font.size = Pt(9)
        code_run.font.color.rgb = self.COLOR_PRIMARY_GRAY
        
        # Hintergrundfarbe für Code-Block (grau)
        shading_elm = OxmlElement('w:shd')
        shading_elm.set(qn('w:fill'), 'F5F5F5')
        code_para._element.get_or_add_pPr().append(shading_elm)
        
        # Padding für Code-Block
        pPr = code_para._element.get_or_add_pPr()
        ind = OxmlElement('w:ind')
        ind.set(qn('w:left'), '300')
        ind.set(qn('w:right'), '300')
        pPr.append(ind)
        
        doc.add_paragraph()  # Leerzeile
    
    def _add_quote_element(self, doc, element: ParsedElement):
        """Fügt ein Zitat hinzu"""
        para = doc.add_paragraph()
        
        # Anführungszeichen
        quote_start = para.add_run('"')
        quote_start.font.name = self.font_name
        quote_start.font.size = Pt(11)
        quote_start.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        # Zitat-Inhalt
        self._add_formatted_runs(para, element.content)
        
        # Schließende Anführungszeichen
        quote_end = para.add_run('"')
        quote_end.font.name = self.font_name
        quote_end.font.size = Pt(11)
        quote_end.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        # Formatiere alle Runs
        for run in para.runs:
            if run != quote_start and run != quote_end:
                run.font.name = self.font_name
                run.font.size = Pt(11)
                run.font.italic = True
                run.font.color.rgb = self.COLOR_SECONDARY_GRAY
        
        # Einrückung für Zitat
        para.paragraph_format.left_indent = Cm(1.5)
        para.paragraph_format.right_indent = Cm(1.5)
        
        # Grüner Rand links
        pBdr = OxmlElement('w:pBdr')
        left = OxmlElement('w:left')
        left.set(qn('w:val'), 'single')
        left.set(qn('w:sz'), '12')
        left.set(qn('w:space'), '10')
        left.set(qn('w:color'), '45BA7F')
        pBdr.append(left)
        para._element.get_or_add_pPr().append(pBdr)
        
        doc.add_paragraph()  # Leerzeile
    
    def _add_horizontal_rule_element(self, doc):
        """Fügt eine horizontale Linie hinzu"""
        para = doc.add_paragraph()
        self._add_horizontal_line(para, self.COLOR_PRIMARY_GREEN)
        doc.add_paragraph()  # Leerzeile
    
    def _add_table_element(self, doc, element: ParsedElement):
        """Fügt eine Tabelle hinzu"""
        table_data = element.content
        headers = table_data['headers']
        rows = table_data['rows']
        
        # Erstelle Tabelle
        num_cols = len(headers)
        num_rows = len(rows) + 1  # +1 für Header
        
        table = doc.add_table(rows=num_rows, cols=num_cols)
        table.style = 'Light Grid Accent 1'
        
        # Header-Zeile
        header_row = table.rows[0]
        for idx, header_text in enumerate(headers):
            cell = header_row.cells[idx]
            cell.text = header_text
            
            # Header-Formatierung (grüner Hintergrund)
            shading_elm = OxmlElement('w:shd')
            shading_elm.set(qn('w:fill'), '43AE61')
            cell._element.get_or_add_tcPr().append(shading_elm)
            
            # Text-Formatierung
            for para in cell.paragraphs:
                for run in para.runs:
                    run.font.name = self.font_name
                    run.font.bold = True
                    run.font.size = Pt(11)
                    run.font.color.rgb = self.COLOR_WHITE
        
        # Datenzeilen
        for row_idx, row_data in enumerate(rows):
            table_row = table.rows[row_idx + 1]
            for col_idx, cell_text in enumerate(row_data):
                cell = table_row.cells[col_idx]
                cell.text = cell_text
                
                # Zellen-Formatierung
                shading_elm = OxmlElement('w:shd')
                shading_elm.set(qn('w:fill'), 'F5F5F5')
                cell._element.get_or_add_tcPr().append(shading_elm)
                
                # Text-Formatierung
                for para in cell.paragraphs:
                    for run in para.runs:
                        run.font.name = self.font_name
                        run.font.size = Pt(10)
                        run.font.color.rgb = self.COLOR_PRIMARY_GRAY
        
        doc.add_paragraph()  # Leerzeile nach Tabelle
    
    def _add_formatted_runs(self, paragraph, content: List):
        """
        Fügt formatierte Runs zu einem Paragraph hinzu
        
        Args:
            paragraph: Word-Paragraph
            content: Liste von (text, styles) Tupeln
        """
        for text, styles in content:
            run = paragraph.add_run(text)
            
            # Apply styles
            if 'bold' in styles:
                run.font.bold = True
            if 'italic' in styles:
                run.font.italic = True
            if 'code' in styles:
                run.font.name = 'Courier New'
                run.font.size = Pt(10)
                run.font.color.rgb = self.COLOR_ACCENT_PURPLE
                # Grauer Hintergrund für inline code
                shading_elm = OxmlElement('w:shd')
                shading_elm.set(qn('w:fill'), 'F5F5F5')
                run._element.get_or_add_rPr().append(shading_elm)
            if 'strikethrough' in styles:
                run.font.strike = True
            if 'link' in styles:
                run.font.color.rgb = self.COLOR_PRIMARY_GREEN
                run.font.underline = True


# Convenience-Funktion
def create_docx_from_markdown(markdown_text: str, title: Optional[str] = None,
                              author: Optional[str] = None,
                              color_config: Optional[ColorConfig] = None,
                              company_config: Optional[CompanyConfig] = None) -> str:
    """
    Erstellt ein Word-Dokument aus Markdown-Text
    
    Args:
        markdown_text: Markdown-formatierter Text
        title: Optionaler Dokumententitel
        author: Optionaler Autor
        color_config: Optionale Farb-Konfiguration
        company_config: Optionale Firmendaten-Konfiguration
        
    Returns:
        Pfad zum erstellten Word-Dokument
    """
    generator = MarkdownDocxGenerator(color_config, company_config)
    return generator.create_markdown_docx(markdown_text, title, author)
