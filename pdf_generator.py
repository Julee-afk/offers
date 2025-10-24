from reportlab.lib.pagesizes import A4  # type: ignore
from reportlab.lib.units import cm  # type: ignore
from reportlab.lib.colors import HexColor  # type: ignore
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, KeepTogether  # type: ignore
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle  # type: ignore
from reportlab.lib.enums import TA_JUSTIFY  # type: ignore
from reportlab.pdfbase import pdfmetrics  # type: ignore
from reportlab.pdfbase.ttfonts import TTFont  # type: ignore
from datetime import datetime
import tempfile
import os
import re
from typing import Optional
from color_config import ColorConfig
from company_config import CompanyConfig

class PDFGenerator:
    """
    Professioneller PDF-Generator für VerumVita® Angebotsbeschreibungen
    mit Corporate Design, strukturiertem Layout und Markdown-Support
    
    Neue Features:
    - Markdown-Parsing (inspiriert von llm-markdown)
    - Kompakte Beschreibungen (1-2 Seiten)
    - Bessere Strukturierung durch Markdown-Formatierung
    """
    
    # VerumVita® Brand Colors
    COLOR_PRIMARY_GREEN = HexColor("#43AE61")
    COLOR_SECONDARY_GREEN = HexColor("#45BA7F")
    COLOR_PRIMARY_GRAY = HexColor("#5D646C")
    COLOR_SECONDARY_GRAY = HexColor("#939BA0")
    COLOR_ACCENT_PURPLE = HexColor("#9203B6")
    COLOR_WHITE = HexColor("#ffffff")
    
    def __init__(self, color_config: Optional[ColorConfig] = None, company_config: Optional[CompanyConfig] = None):
        """
        Initialisiert den PDF-Generator
        
        Args:
            color_config: Optionale Farb-Konfiguration. Falls None, werden VerumVita Standard-Farben verwendet.
            company_config: Optionale Firmendaten-Konfiguration. Falls None, werden VerumVita Standard-Daten verwendet.
        """
        self.width, self.height = A4
        self.color_config = color_config if color_config is not None else ColorConfig.get_default()
        self.company_config = company_config if company_config is not None else CompanyConfig.get_default()
        
        # Farben aus Config als HexColor-Objekte
        self.COLOR_PRIMARY_GREEN = HexColor(self.color_config.heading_1)
        self.COLOR_SECONDARY_GREEN = HexColor(self.color_config.button_hover)
        self.COLOR_PRIMARY_GRAY = HexColor(self.color_config.main_text)
        self.COLOR_SECONDARY_GRAY = HexColor(self.color_config.emphasized_text)
        self.COLOR_ACCENT_PURPLE = HexColor("#9203B6")  # Bleibt fix
        self.COLOR_WHITE = HexColor("#ffffff")
        
        self._register_fonts()
        self.styles = self._create_custom_styles()
    
    def _register_fonts(self):
        """Registriert die Oswald-Schriftart, falls verfügbar"""
        try:
            # Versuche Oswald zu registrieren
            # Falls die Schriftdatei nicht vorhanden ist, wird Helvetica als Fallback verwendet
            from urllib.request import urlopen
            
            # Google Fonts API für Oswald
            font_url = "https://github.com/google/fonts/raw/main/ofl/oswald/Oswald%5Bwght%5D.ttf"
            
            try:
                response = urlopen(font_url, timeout=5)
                font_data = response.read()
                
                # Temporäre Datei für die Schriftart erstellen
                temp_font = tempfile.NamedTemporaryFile(delete=False, suffix='.ttf')
                temp_font.write(font_data)
                temp_font.close()
                
                # Registriere die Schriftart
                pdfmetrics.registerFont(TTFont('Oswald', temp_font.name))
                pdfmetrics.registerFont(TTFont('Oswald-Bold', temp_font.name))
                
                # Cleanup
                os.remove(temp_font.name)
                
                self.font_name = 'Oswald'
                self.font_name_bold = 'Oswald-Bold'
                print("✓ Oswald-Schriftart erfolgreich geladen")
            except Exception as e:
                print(f"⚠ Konnte Oswald-Schriftart nicht laden, verwende Helvetica als Fallback: {e}")
                self.font_name = 'Helvetica'
                self.font_name_bold = 'Helvetica-Bold'
        except Exception as e:
            print(f"⚠ Verwende Helvetica als Fallback-Schriftart: {e}")
            self.font_name = 'Helvetica'
            self.font_name_bold = 'Helvetica-Bold'
    
    def _create_custom_styles(self):
        """Erstellt benutzerdefinierte Textstile im VerumVita-Design"""
        styles = getSampleStyleSheet()
        
        # Überschrift 1 (# in Markdown)
        styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=HexColor(self.color_config.heading_1),
            spaceAfter=30,
            spaceBefore=20,
            fontName=self.font_name_bold
        ))
        
        # Überschrift 2 (## in Markdown)
        styles.add(ParagraphStyle(
            name='CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=HexColor(self.color_config.heading_2),
            spaceAfter=12,
            spaceBefore=12,
            fontName=self.font_name_bold
        ))
        
        # Überschrift 3 (### in Markdown)
        styles.add(ParagraphStyle(
            name='CustomHeading3',
            parent=styles['Heading3'],
            fontSize=13,
            textColor=HexColor(self.color_config.heading_3),
            spaceAfter=8,
            spaceBefore=8,
            fontName=self.font_name_bold
        ))
        
        # Normaler Text
        styles.add(ParagraphStyle(
            name='CustomBody',
            parent=styles['BodyText'],
            fontSize=11,
            textColor=HexColor(self.color_config.main_text),
            alignment=TA_JUSTIFY,
            spaceAfter=10,
            leading=14,
            fontName=self.font_name
        ))
        
        # Bullet-Point Stil
        styles.add(ParagraphStyle(
            name='CustomBullet',
            parent=styles['BodyText'],
            fontSize=11,
            textColor=HexColor(self.color_config.main_text),
            leftIndent=20,
            spaceAfter=8,
            leading=14,
            bulletIndent=10,
            fontName=self.font_name
        ))
        
        # Kursiver/Betonter Text
        styles.add(ParagraphStyle(
            name='CustomEmphasis',
            parent=styles['BodyText'],
            fontSize=11,
            textColor=HexColor(self.color_config.emphasized_text),
            alignment=TA_JUSTIFY,
            spaceAfter=8,
            leading=14,
            fontName=self.font_name
        ))
        
        # Kleinerer Text
        styles.add(ParagraphStyle(
            name='CustomSmall',
            parent=styles['BodyText'],
            fontSize=9,
            textColor=HexColor(self.color_config.small_text),
            spaceAfter=6,
            fontName=self.font_name
        ))
        
        return styles
    
    def _parse_markdown(self, text):
        """
        Konvertiert einfaches Markdown in ReportLab-kompatible HTML-ähnliche Tags
        
        Unterstützt:
        - # Überschrift 1
        - ## Überschrift 2
        - **fett**
        - *kursiv*
        - _kursiv_
        """
        if not text:
            return text
        
        # Zeilen verarbeiten
        lines = text.split('\n')
        processed_lines = []
        
        for line in lines:
            # Überschriften
            if line.startswith('### '):
                processed_lines.append(('heading3', line[4:]))
            elif line.startswith('## '):
                processed_lines.append(('heading2', line[3:]))
            elif line.startswith('# '):
                processed_lines.append(('heading1', line[2:]))
            # Normaler Text
            else:
                # Inline-Markdown verarbeiten
                line = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', line)  # **fett**
                line = re.sub(r'\*(.+?)\*', r'<i>\1</i>', line)      # *kursiv*
                line = re.sub(r'_(.+?)_', r'<i>\1</i>', line)        # _kursiv_
                processed_lines.append(('text', line))
        
        return processed_lines
    
    def _add_markdown_content(self, story, markdown_text):
        """
        Fügt Markdown-formatierten Text zur Story hinzu
        Hält Überschriften mit folgendem Inhalt zusammen (verhindert 'orphan headings')
        """
        parsed = self._parse_markdown(markdown_text)
        
        i = 0
        while i < len(parsed):
            line_type, content = parsed[i]
            
            if not content.strip():
                i += 1
                continue
            
            # Wenn es eine Überschrift ist, sammle sie mit folgendem Inhalt
            if line_type in ['heading1', 'heading2', 'heading3']:
                section_content = []
                
                # Überschrift hinzufügen
                if line_type == 'heading1':
                    section_content.append(Paragraph(content, self.styles['CustomTitle']))
                elif line_type == 'heading2':
                    section_content.append(Paragraph(content, self.styles['CustomHeading']))
                elif line_type == 'heading3':
                    section_content.append(Paragraph(content, self.styles['CustomHeading3']))
                
                section_content.append(Spacer(1, 0.1*cm))
                
                # Sammle mindestens die nächsten 2-3 Absätze (oder bis zur nächsten Überschrift)
                j = i + 1
                collected_paragraphs = 0
                while j < len(parsed) and collected_paragraphs < 3:
                    next_type, next_content = parsed[j]
                    
                    if not next_content.strip():
                        j += 1
                        continue
                    
                    # Stoppe bei nächster Überschrift
                    if next_type in ['heading1', 'heading2', 'heading3']:
                        break
                    
                    # Füge Textabsatz hinzu
                    if next_type == 'text':
                        if next_content.startswith('*') and not next_content.startswith('**'):
                            section_content.append(Paragraph(next_content[1:].strip(), self.styles['CustomEmphasis']))
                        else:
                            section_content.append(Paragraph(next_content, self.styles['CustomBody']))
                        section_content.append(Spacer(1, 0.1*cm))
                        collected_paragraphs += 1
                    
                    j += 1
                
                # Überschrift + Inhalt zusammenhalten
                story.append(KeepTogether(section_content))
                i = j  # Springe zum nächsten noch nicht verarbeiteten Element
                
            else:
                # Normaler Text ohne vorangehende Überschrift
                if content.startswith('*') and not content.startswith('**'):
                    story.append(Paragraph(content[1:].strip(), self.styles['CustomEmphasis']))
                else:
                    story.append(Paragraph(content, self.styles['CustomBody']))
                story.append(Spacer(1, 0.1*cm))
                i += 1
    
    def _draw_header(self, c, doc):
        """Zeichnet den Header mit VerumVita-Icons und Firmeninfo"""
        c.saveState()
        
        # Dynamische Header-Höhe für Icons (3.5cm für ausreichend Platz)
        header_height = 3.5*cm
        
        # Header-Hintergrund mit konfigurierbarer Farbe
        c.setFillColor(HexColor(self.color_config.header_background))
        c.rect(0, self.height - header_height, self.width, header_height, fill=True, stroke=False)
        
        # Icons einfügen (links im Header, 300x100px Original)
        icons_path = os.path.join(os.path.dirname(__file__), 'public', 'icons.png')
        if os.path.exists(icons_path):
            try:
                # Icons dynamisch skalieren: Maximale Höhe 2.5cm (lässt 1cm Padding oben/unten)
                max_icon_height = 2.5*cm
                
                # Original-Verhältnis der Icons: 300x100px = 3:1
                icon_aspect_ratio = 3.0
                icon_height = max_icon_height
                icon_width = icon_height * icon_aspect_ratio
                
                # Icons vertikal zentriert im Header platzieren
                header_bottom = self.height - header_height
                y_position = header_bottom + (header_height - icon_height) / 2
                
                # Icons links mit etwas Abstand (1.5cm vom Rand)
                x_position = 1.5*cm
                
                # Icons direkt auf grünem Hintergrund zeichnen (ohne zusätzlichen Block)
                # Die Icons sollten transparenten Hintergrund haben, der den grünen Header durchscheinen lässt
                c.drawImage(icons_path, x_position, y_position, 
                           width=icon_width, height=icon_height, 
                           preserveAspectRatio=True, mask='auto')
            except Exception as e:
                print(f"⚠ Icons konnten nicht geladen werden: {e}")
                # Fallback: Firmenname als Text (weiß auf grünem Hintergrund)
                c.setFillColor(self.COLOR_WHITE)
                c.setFont(self.font_name_bold, 12)
                company_info = f"{self.company_config.company_name}, {self.company_config.company_address}, {self.company_config.company_city}"
                c.drawString(2*cm, self.height - header_height/2, company_info)
        else:
            # Fallback: Firmenname als Text (weiß auf grünem Hintergrund)
            c.setFillColor(self.COLOR_WHITE)
            c.setFont(self.font_name_bold, 12)
            company_info = f"{self.company_config.company_name}, {self.company_config.company_address}, {self.company_config.company_city}"
            c.drawString(2*cm, self.height - header_height/2, company_info)
        
        # Adresse (rechtsbündig, weiß auf grünem Hintergrund)
        c.setFillColor(self.COLOR_WHITE)
        c.setFont(self.font_name, 9)
        address_x = self.width - 1.5*cm
        
        # Adresse vertikal zentriert (3 Zeilen)
        address_line_height = 0.4*cm
        total_address_height = 3 * address_line_height
        address_start_y = self.height - (header_height - total_address_height) / 2 - 0.4*cm
        
        c.drawRightString(address_x, address_start_y, self.company_config.company_address)
        c.drawRightString(address_x, address_start_y - address_line_height, self.company_config.company_city)
        c.drawRightString(address_x, address_start_y - 2*address_line_height, self.company_config.company_email)
        
        c.restoreState()
    
    def _draw_footer(self, c, doc):
        """Zeichnet den Footer mit Kontaktdaten und grünem Hintergrund"""
        c.saveState()
        
        # Footer-Höhe
        footer_height = 2.5*cm
        
        # Footer-Hintergrund mit konfigurierbarer Farbe
        c.setFillColor(HexColor(self.color_config.footer_background))
        c.rect(0, 0, self.width, footer_height, fill=True, stroke=False)
        
        # Footer-Text (weiß auf grünem Hintergrund)
        c.setFillColor(self.COLOR_WHITE)
        c.setFont(self.font_name, 8)
        
        # Firmenname und Adresse
        footer_text = f"{self.company_config.company_name} | {self.company_config.company_address}, {self.company_config.company_city}"
        c.drawCentredString(self.width / 2, 1.8*cm, footer_text)
        
        # Kontaktinformationen
        footer_contact = f"{self.company_config.company_phone} | {self.company_config.company_email} | {self.company_config.company_web}"
        c.drawCentredString(self.width / 2, 1.3*cm, footer_contact)
        
        # Seitenzahl (rechtsbündig)
        c.setFont(self.font_name, 7)
        c.drawRightString(self.width - 1.5*cm, 0.8*cm, f"Seite {doc.page}")
        
        c.restoreState()
    
    def create_offer_pdf(self, offer_content, project_title, contact_person, 
                         validity_days, image_path=None):
        """
        Erstellt ein professionelles Angebots-PDF (Angebotsbeschreibung, max. 1-2 Seiten)
        
        Args:
            offer_content: Dictionary mit Angebotsinhalten (aus Gemini)
            project_title: Titel des Projekts
            contact_person: Ansprechpartner beim Kunden
            validity_days: Gültigkeit des Angebots in Tagen
            image_path: Pfad zum generierten Titelbild (optional)
            
        Returns:
            Pfad zum erstellten PDF
        """
        # Temporäre Datei erstellen
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        pdf_path = temp_file.name
        temp_file.close()
        
        # PDF-Dokument erstellen (topMargin angepasst für größeren Header)
        doc = SimpleDocTemplate(
            pdf_path,
            pagesize=A4,
            rightMargin=2*cm,
            leftMargin=2*cm,
            topMargin=4.5*cm,  # Erhöht für 3.5cm Header + Abstand
            bottomMargin=3.5*cm  # Erhöht für 2.5cm Footer + Abstand
        )
        
        # Story (Inhalt) zusammenstellen
        story = []
        
        # Datum (ohne Angebotsnummer)
        today = datetime.now()
        
        # Dokumenten-Info
        info_style = self.styles['CustomSmall']
        story.append(Paragraph(f"<b>Datum:</b> {today.strftime('%d.%m.%Y')}", info_style))
        story.append(Spacer(1, 0.5*cm))
        
        # Ansprechpartner
        if contact_person:
            story.append(Paragraph(f"<b>An:</b> {contact_person}", self.styles['CustomBody']))
            story.append(Spacer(1, 0.3*cm))
        
        # Titel
        story.append(Paragraph(f"<b>{project_title}</b>", self.styles['CustomTitle']))
        story.append(Spacer(1, 0.3*cm))
        
        # Titelbild (optional)
        if image_path and os.path.exists(image_path):
            try:
                img = Image(image_path, width=14*cm, height=8*cm)
                story.append(img)
                story.append(Spacer(1, 0.5*cm))
            except Exception as e:
                print(f"Warnung: Bild konnte nicht eingefügt werden: {e}")
        
        # Einleitung (mit Markdown-Support)
        introduction = offer_content.get('introduction', '')
        if introduction:
            self._add_markdown_content(story, introduction)
            story.append(Spacer(1, 0.3*cm))
        
        # Kernkompetenzen / Leistungen
        capabilities = offer_content.get('capabilities', [])
        if capabilities:
            # KeepTogether: Überschrift und Inhalt zusammenhalten
            section_content = []
            section_content.append(Paragraph("<b>Unsere Leistungen für Sie</b>", self.styles['CustomHeading']))
            for capability in capabilities:
                # Markdown-Formatierung für einzelne Einträge
                capability = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', capability)
                section_content.append(Paragraph(f"• {capability}", self.styles['CustomBody']))
            story.append(KeepTogether(section_content))
            story.append(Spacer(1, 0.4*cm))
        
        # Lösungsansatz (mit Markdown-Support)
        approach = offer_content.get('approach', '')
        if approach:
            self._add_markdown_content(story, approach)
            story.append(Spacer(1, 0.3*cm))
        
        # Umfang und Zeitrahmen (mit Markdown-Support)
        scope_estimate = offer_content.get('scope_estimate', '')
        if scope_estimate:
            self._add_markdown_content(story, scope_estimate)
            story.append(Spacer(1, 0.3*cm))
        
        # Investitionsrahmen (mit Markdown-Support)
        investment_range = offer_content.get('investment_range', '')
        if investment_range:
            self._add_markdown_content(story, investment_range)
            story.append(Spacer(1, 0.3*cm))
        
        # Call-to-Action / Nächste Schritte (mit Markdown-Support)
        call_to_action = offer_content.get('call_to_action', '')
        if call_to_action:
            self._add_markdown_content(story, call_to_action)
            story.append(Spacer(1, 0.5*cm))
        
        # Grußformel
        story.append(Paragraph("Mit freundlichen Grüßen", self.styles['CustomBody']))
        story.append(Spacer(1, 1*cm))
        story.append(Paragraph(f"<b>{self.company_config.company_name}</b>", self.styles['CustomBody']))
        
        # PDF erstellen mit Header und Footer auf allen Seiten
        def draw_page(canvas, doc):
            """Zeichnet Header und Footer auf jeder Seite"""
            self._draw_header(canvas, doc)
            self._draw_footer(canvas, doc)
        
        doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
        
        return pdf_path
