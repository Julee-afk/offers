"""
Markdown-zu-PDF-Generator mit VerumVita® Corporate Design
Konvertiert geparste Markdown-Dokumente in professionelle PDFs
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, Preformatted
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
import tempfile
import os
from typing import List, Optional

from markdown_parser import ParsedDocument, ParsedElement, parse_markdown
from pdf_generator import PDFGenerator
from color_config import ColorConfig
from company_config import CompanyConfig


class MarkdownPDFGenerator(PDFGenerator):
    """
    Spezialisierter PDF-Generator für Markdown-Dokumente
    Erbt Design-Elemente vom Standard-PDFGenerator
    """
    
    def __init__(self, color_config: Optional[ColorConfig] = None, company_config: Optional[CompanyConfig] = None):
        super().__init__(color_config, company_config)
        self._add_markdown_styles()
    
    def _add_markdown_styles(self):
        """Fügt zusätzliche Styles für Markdown-Elemente hinzu"""
        
        # Code-Block-Stil
        self.styles.add(ParagraphStyle(
            name='CodeBlock',
            parent=self.styles['BodyText'],
            fontSize=9,
            textColor=self.COLOR_PRIMARY_GRAY,
            backColor=HexColor("#F5F5F5"),
            fontName='Courier',
            leftIndent=15,
            rightIndent=15,
            spaceBefore=8,
            spaceAfter=8,
            borderPadding=10
        ))
        
        # Inline-Code-Stil
        self.styles.add(ParagraphStyle(
            name='InlineCode',
            parent=self.styles['BodyText'],
            fontSize=10,
            textColor=self.COLOR_ACCENT_PURPLE,
            fontName='Courier',
            backColor=HexColor("#F5F5F5")
        ))
        
        # Zitat-Stil
        self.styles.add(ParagraphStyle(
            name='Quote',
            parent=self.styles['BodyText'],
            fontSize=11,
            textColor=self.COLOR_SECONDARY_GRAY,
            leftIndent=30,
            rightIndent=30,
            spaceBefore=10,
            spaceAfter=10,
            borderPadding=5,
            borderColor=self.COLOR_SECONDARY_GREEN,
            borderWidth=2,
            fontName=self.font_name
        ))
        
        # Überschrift 4 (#### in Markdown)
        self.styles.add(ParagraphStyle(
            name='CustomHeading4',
            parent=self.styles['Heading4'],
            fontSize=11,
            textColor=self.COLOR_PRIMARY_GREEN,
            spaceAfter=6,
            spaceBefore=6,
            fontName=self.font_name_bold
        ))
    
    def create_markdown_pdf(self, markdown_text: str, title: Optional[str] = None, 
                           author: Optional[str] = None) -> str:
        """
        Erstellt ein PDF aus Markdown-Text
        
        Args:
            markdown_text: Markdown-formatierter Text
            title: Optionaler Dokumententitel (überschreibt H1)
            author: Optionaler Autor/Ersteller
            
        Returns:
            Pfad zum erstellten PDF
        """
        # Parse Markdown
        parsed_doc = parse_markdown(markdown_text)
        
        # Temporäre Datei erstellen
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        pdf_path = temp_file.name
        temp_file.close()
        
        # PDF-Dokument erstellen
        doc = SimpleDocTemplate(
            pdf_path,
            pagesize=A4,
            rightMargin=2*cm,
            leftMargin=2*cm,
            topMargin=4.5*cm,
            bottomMargin=3.5*cm
        )
        
        # Story zusammenstellen
        story = []
        
        # Datum
        today = datetime.now()
        date_para = Paragraph(
            f"<b>Erstellt:</b> {today.strftime('%d.%m.%Y')}",
            self.styles['CustomSmall']
        )
        story.append(date_para)
        story.append(Spacer(1, 0.3*cm))
        
        # Titel (falls vorhanden)
        doc_title = title or parsed_doc.title or "Dokument"
        title_para = Paragraph(f"<b>{doc_title}</b>", self.styles['CustomTitle'])
        story.append(title_para)
        story.append(Spacer(1, 0.5*cm))
        
        # Autor (optional)
        if author:
            author_para = Paragraph(f"<i>von {author}</i>", self.styles['CustomEmphasis'])
            story.append(author_para)
            story.append(Spacer(1, 0.5*cm))
        
        # Elemente hinzufügen
        for element in parsed_doc.elements:
            self._add_element_to_story(story, element)
        
        # PDF erstellen mit Header und Footer
        def draw_page(canvas, doc):
            self._draw_header(canvas, doc)
            self._draw_footer(canvas, doc)
        
        doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
        
        return pdf_path
    
    def _add_element_to_story(self, story: List, element: ParsedElement):
        """Fügt ein geparste Element zur Story hinzu"""
        
        if element.element_type == 'heading':
            self._add_heading_element(story, element)
        
        elif element.element_type == 'paragraph':
            self._add_paragraph_element(story, element)
        
        elif element.element_type == 'list':
            self._add_list_element(story, element)
        
        elif element.element_type == 'code_block':
            self._add_code_block_element(story, element)
        
        elif element.element_type == 'quote':
            self._add_quote_element(story, element)
        
        elif element.element_type == 'hr':
            self._add_horizontal_rule_element(story)
        
        elif element.element_type == 'table':
            self._add_table_element(story, element)
    
    def _add_heading_element(self, story: List, element: ParsedElement):
        """Fügt eine Überschrift hinzu"""
        level = element.level or 1
        text = self._format_inline_content(element.content)
        
        # Style basierend auf Level wählen
        style_map = {
            1: 'CustomTitle',
            2: 'CustomHeading',
            3: 'CustomHeading3',
            4: 'CustomHeading4',
            5: 'CustomHeading4',
            6: 'CustomHeading4'
        }
        
        style = self.styles[style_map.get(level, 'CustomHeading')]
        
        # Überschrift mit folgendem Inhalt zusammenhalten
        para = Paragraph(text, style)
        story.append(para)
        story.append(Spacer(1, 0.2*cm))
    
    def _add_paragraph_element(self, story: List, element: ParsedElement):
        """Fügt einen Absatz hinzu"""
        text = self._format_inline_content(element.content)
        para = Paragraph(text, self.styles['CustomBody'])
        story.append(para)
        story.append(Spacer(1, 0.2*cm))
    
    def _add_list_element(self, story: List, element: ParsedElement):
        """Fügt eine Liste hinzu"""
        is_ordered = element.metadata.get('ordered', False)
        
        for idx, item in enumerate(element.content):
            level = item['level']
            content = self._format_inline_content(item['content'])
            
            # Einrückung basierend auf Level
            indent = level * 20
            
            # Bullet oder Nummer
            if is_ordered:
                bullet_text = f"{idx + 1}."
            else:
                bullet_text = "•"
            
            # Formatierter Text mit Bullet
            formatted_text = f"{bullet_text} {content}"
            
            style = ParagraphStyle(
                name=f'ListItem_{level}',
                parent=self.styles['CustomBullet'],
                leftIndent=indent + 20,
                bulletIndent=indent + 10
            )
            
            para = Paragraph(formatted_text, style)
            story.append(para)
        
        story.append(Spacer(1, 0.3*cm))
    
    def _add_code_block_element(self, story: List, element: ParsedElement):
        """Fügt einen Code-Block hinzu"""
        code_text = element.content
        language = element.language or 'text'
        
        # Erstelle Code-Block mit Sprach-Label
        label = Paragraph(
            f"<b>Code ({language}):</b>",
            self.styles['CustomSmall']
        )
        story.append(label)
        
        # Code als Preformatted Text
        code = Preformatted(
            code_text,
            self.styles['CodeBlock'],
            maxLineLength=80
        )
        
        story.append(KeepTogether([label, code]))
        story.append(Spacer(1, 0.3*cm))
    
    def _add_quote_element(self, story: List, element: ParsedElement):
        """Fügt ein Zitat hinzu"""
        text = self._format_inline_content(element.content)
        
        # Zitat mit Anführungszeichen
        quote_text = f'"{text}"'
        para = Paragraph(quote_text, self.styles['Quote'])
        story.append(para)
        story.append(Spacer(1, 0.2*cm))
    
    def _add_horizontal_rule_element(self, story: List):
        """Fügt eine horizontale Linie hinzu"""
        # Grüne Linie
        from reportlab.platypus import HRFlowable
        hr = HRFlowable(
            width="100%",
            thickness=2,
            color=self.COLOR_PRIMARY_GREEN,
            spaceBefore=10,
            spaceAfter=10
        )
        story.append(hr)
    
    def _add_table_element(self, story: List, element: ParsedElement):
        """Fügt eine Tabelle hinzu"""
        table_data = element.content
        headers = table_data['headers']
        rows = table_data['rows']
        
        # Baue Tabellendaten
        data = [headers] + rows
        
        # Erstelle Tabelle
        table = Table(data, repeatRows=1)
        
        # Style für Tabelle
        table_style = TableStyle([
            # Header
            ('BACKGROUND', (0, 0), (-1, 0), self.COLOR_PRIMARY_GREEN),
            ('TEXTCOLOR', (0, 0), (-1, 0), self.COLOR_WHITE),
            ('FONTNAME', (0, 0), (-1, 0), self.font_name_bold),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('TOPPADDING', (0, 0), (-1, 0), 12),
            
            # Daten
            ('BACKGROUND', (0, 1), (-1, -1), HexColor("#F5F5F5")),
            ('TEXTCOLOR', (0, 1), (-1, -1), self.COLOR_PRIMARY_GRAY),
            ('FONTNAME', (0, 1), (-1, -1), self.font_name),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('GRID', (0, 0), (-1, -1), 1, self.COLOR_SECONDARY_GRAY),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 1), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
        ])
        
        table.setStyle(table_style)
        story.append(table)
        story.append(Spacer(1, 0.3*cm))
    
    def _format_inline_content(self, content: List) -> str:
        """
        Formatiert inline-Content mit Styles
        
        Args:
            content: Liste von (text, styles) Tupeln
            
        Returns:
            HTML-ähnlicher String für ReportLab
        """
        if isinstance(content, str):
            return content
        
        formatted_parts = []
        
        for text, styles in content:
            # Escape special characters
            text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            
            # Apply styles
            if 'bold' in styles:
                text = f"<b>{text}</b>"
            if 'italic' in styles:
                text = f"<i>{text}</i>"
            if 'code' in styles:
                text = f"<font name='Courier' color='#9203B6' backColor='#F5F5F5'>{text}</font>"
            if 'strikethrough' in styles:
                text = f"<strike>{text}</strike>"
            if 'link' in styles:
                text = f"<u><font color='#43AE61'>{text}</font></u>"
            
            formatted_parts.append(text)
        
        return ''.join(formatted_parts)


# Convenience-Funktion
def create_pdf_from_markdown(markdown_text: str, title: Optional[str] = None,
                             author: Optional[str] = None, 
                             color_config: Optional[ColorConfig] = None,
                             company_config: Optional[CompanyConfig] = None) -> str:
    """
    Erstellt ein PDF aus Markdown-Text
    
    Args:
        markdown_text: Markdown-formatierter Text
        title: Optionaler Dokumententitel
        author: Optionaler Autor
        color_config: Optionale Farb-Konfiguration
        company_config: Optionale Firmendaten-Konfiguration
        
    Returns:
        Pfad zum erstellten PDF
    """
    generator = MarkdownPDFGenerator(color_config, company_config)
    return generator.create_markdown_pdf(markdown_text, title, author)
