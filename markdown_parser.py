"""
Markdown Parser für KI-generierte Texte
Konvertiert Markdown-Syntax in strukturierte Dokument-Elemente
für PDF- und Word-Generierung mit VerumVita® Design
"""

import re
from typing import List, Tuple, Optional, Dict, Any
from dataclasses import dataclass, field


@dataclass
class ParsedElement:
    """Repräsentiert ein einzelnes Markdown-Element"""
    element_type: str  # 'heading', 'paragraph', 'list', 'code', 'quote', 'table', 'hr'
    content: Any       # Text oder Liste von Inhalten
    level: Optional[int] = None      # Heading-Level (1-6) oder Listen-Ebene
    style: List[str] = field(default_factory=list)  # ['bold', 'italic', 'code', 'strikethrough']
    language: Optional[str] = None   # Programmiersprache für Code-Blöcke
    metadata: Dict[str, Any] = field(default_factory=dict)  # Zusätzliche Metadaten


@dataclass
class ParsedDocument:
    """Repräsentiert ein vollständig geparste Markdown-Dokument"""
    elements: List[ParsedElement] = field(default_factory=list)
    title: Optional[str] = None
    
    def add_element(self, element: ParsedElement):
        """Fügt ein Element zum Dokument hinzu"""
        self.elements.append(element)


class MarkdownParser:
    """
    Vollständiger Markdown-Parser für KI-generierte Texte
    
    Unterstützt:
    - Überschriften (# bis ######)
    - Inline-Formatierung (fett, kursiv, code, durchgestrichen)
    - Listen (geordnet, ungeordnet, verschachtelt)
    - Code-Blöcke mit Syntax-Highlighting
    - Zitate
    - Horizontale Linien
    - Tabellen
    - Links
    """
    
    # Regex-Patterns für Markdown-Elemente
    HEADING_PATTERN = re.compile(r'^(#{1,6})\s+(.+)$')
    BOLD_PATTERN = re.compile(r'\*\*(.+?)\*\*|__(.+?)__')
    ITALIC_PATTERN = re.compile(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)|_(.+?)_')
    CODE_PATTERN = re.compile(r'`([^`]+)`')
    STRIKETHROUGH_PATTERN = re.compile(r'~~(.+?)~~')
    LINK_PATTERN = re.compile(r'\[([^\]]+)\]\(([^\)]+)\)')
    UNORDERED_LIST_PATTERN = re.compile(r'^(\s*)([-*+])\s+(.+)$')
    ORDERED_LIST_PATTERN = re.compile(r'^(\s*)(\d+)\.\s+(.+)$')
    CODE_BLOCK_PATTERN = re.compile(r'^```(\w+)?$')
    QUOTE_PATTERN = re.compile(r'^>\s+(.+)$')
    HR_PATTERN = re.compile(r'^(\*\*\*|---|___)$')
    TABLE_SEPARATOR_PATTERN = re.compile(r'^\|?[\s:|-]+\|[\s:|-]+')
    
    def __init__(self):
        self.document = ParsedDocument()
        self.in_code_block = False
        self.code_block_lines = []
        self.code_block_language = None
        self.in_table = False
        self.table_headers = []
        self.table_rows = []
    
    def parse(self, markdown_text: str) -> ParsedDocument:
        """
        Parst Markdown-Text und gibt ein strukturiertes Dokument zurück
        
        Args:
            markdown_text: Markdown-formatierter Text
            
        Returns:
            ParsedDocument mit allen geparste Elementen
        """
        if not markdown_text:
            return self.document
        
        lines = markdown_text.split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i]
            
            # Code-Block-Behandlung
            code_match = self.CODE_BLOCK_PATTERN.match(line)
            if code_match:
                if not self.in_code_block:
                    # Start Code-Block
                    self.code_block_language = code_match.group(1) if code_match.group(1) else 'text'
                    self.in_code_block = True
                    self.code_block_lines = []
                else:
                    # Ende Code-Block
                    self._add_code_block()
                    self.in_code_block = False
                i += 1
                continue
            
            if self.in_code_block:
                self.code_block_lines.append(line)
                i += 1
                continue
            
            # Tabellen-Behandlung
            if '|' in line and not self.in_table:
                # Möglicher Start einer Tabelle
                if i + 1 < len(lines) and self.TABLE_SEPARATOR_PATTERN.match(lines[i + 1]):
                    self.in_table = True
                    self.table_headers = self._parse_table_row(line)
                    i += 2  # Skip header and separator
                    continue
            
            if self.in_table:
                if '|' in line and line.strip():
                    self.table_rows.append(self._parse_table_row(line))
                    i += 1
                    continue
                else:
                    # Ende der Tabelle
                    self._add_table()
                    self.in_table = False
                    continue
            
            # Leerzeilen
            if not line.strip():
                i += 1
                continue
            
            # Überschriften
            heading_match = self.HEADING_PATTERN.match(line)
            if heading_match:
                level = len(heading_match.group(1))
                content = heading_match.group(2)
                self._add_heading(content, level)
                
                # Setze ersten H1 als Titel
                if level == 1 and self.document.title is None:
                    self.document.title = content
                
                i += 1
                continue
            
            # Horizontale Linien
            if self.HR_PATTERN.match(line.strip()):
                self._add_horizontal_rule()
                i += 1
                continue
            
            # Zitate
            quote_match = self.QUOTE_PATTERN.match(line)
            if quote_match:
                content = quote_match.group(1)
                self._add_quote(content)
                i += 1
                continue
            
            # Listen (ungeordnet)
            ul_match = self.UNORDERED_LIST_PATTERN.match(line)
            if ul_match:
                list_items, i = self._parse_list(lines, i, ordered=False)
                self._add_list(list_items, ordered=False)
                continue
            
            # Listen (geordnet)
            ol_match = self.ORDERED_LIST_PATTERN.match(line)
            if ol_match:
                list_items, i = self._parse_list(lines, i, ordered=True)
                self._add_list(list_items, ordered=True)
                continue
            
            # Normaler Absatz (mit inline-Formatierung)
            paragraph_lines = [line]
            i += 1
            
            # Sammle zusammenhängende Zeilen für einen Absatz
            while i < len(lines) and lines[i].strip() and not self._is_special_line(lines[i]):
                paragraph_lines.append(lines[i])
                i += 1
            
            paragraph_text = ' '.join(paragraph_lines)
            self._add_paragraph(paragraph_text)
        
        # Cleanup: Falls Code-Block oder Tabelle nicht geschlossen wurde
        if self.in_code_block:
            self._add_code_block()
        if self.in_table:
            self._add_table()
        
        return self.document
    
    def _is_special_line(self, line: str) -> bool:
        """Prüft, ob eine Zeile ein spezielles Markdown-Element ist"""
        return bool(
            self.HEADING_PATTERN.match(line) or
            self.CODE_BLOCK_PATTERN.match(line) or
            self.QUOTE_PATTERN.match(line) or
            self.UNORDERED_LIST_PATTERN.match(line) or
            self.ORDERED_LIST_PATTERN.match(line) or
            self.HR_PATTERN.match(line.strip()) or
            '|' in line
        )
    
    def _parse_inline_formatting(self, text: str) -> List[Tuple[str, List[str]]]:
        """
        Parst inline-Formatierungen (fett, kursiv, code, etc.)
        
        Returns:
            Liste von (text, styles) Tupeln
        """
        # Hilfsfunktion für rekursives Parsing
        parts: List[Tuple[str, List[str]]] = []
        current_pos = 0
        
        # Alle Patterns sammeln (geordnet nach Priorität)
        patterns = [
            ('bold', self.BOLD_PATTERN),
            ('italic', self.ITALIC_PATTERN),
            ('code', self.CODE_PATTERN),
            ('strikethrough', self.STRIKETHROUGH_PATTERN),
            ('link', self.LINK_PATTERN),
        ]
        
        # Finde alle Matches
        matches = []
        for style, pattern in patterns:
            for match in pattern.finditer(text):
                matches.append((match.start(), match.end(), style, match))
        
        # Sortiere nach Position
        matches.sort(key=lambda x: x[0])
        
        # Baue Teile zusammen
        for start, end, style, match in matches:
            # Text vor dem Match
            if current_pos < start:
                plain_text = text[current_pos:start]
                if plain_text:
                    parts.append((plain_text, []))
            
            # Match-Text
            if style == 'link':
                link_text = match.group(1)
                link_url = match.group(2)
                parts.append((f"{link_text} ({link_url})", [style]))
            else:
                matched_text = match.group(1) or match.group(2)
                parts.append((matched_text, [style]))
            
            current_pos = end
        
        # Restlicher Text
        if current_pos < len(text):
            parts.append((text[current_pos:], []))
        
        # Falls keine Formatierung gefunden wurde
        if not parts:
            parts.append((text, []))
        
        return parts
    
    def _parse_list(self, lines: List[str], start_index: int, ordered: bool) -> Tuple[List[Dict], int]:
        """
        Parst eine Liste (geordnet oder ungeordnet) mit Verschachtelung
        
        Returns:
            (list_items, next_index)
        """
        list_items = []
        i = start_index
        pattern = self.ORDERED_LIST_PATTERN if ordered else self.UNORDERED_LIST_PATTERN
        
        while i < len(lines):
            line = lines[i]
            match = pattern.match(line)
            
            if not match:
                break
            
            indent = len(match.group(1))
            content = match.group(3)
            level = indent // 2  # 2 Leerzeichen pro Ebene
            
            # Parse inline-Formatierung im Listenpunkt
            formatted_content = self._parse_inline_formatting(content)
            
            list_items.append({
                'level': level,
                'content': formatted_content,
                'raw_content': content
            })
            
            i += 1
        
        return list_items, i
    
    def _parse_table_row(self, line: str) -> List[str]:
        """Parst eine Tabellenzeile"""
        # Entferne führende/folgende Pipes und splitte
        line = line.strip()
        if line.startswith('|'):
            line = line[1:]
        if line.endswith('|'):
            line = line[:-1]
        
        cells = [cell.strip() for cell in line.split('|')]
        return cells
    
    def _add_heading(self, content: str, level: int):
        """Fügt eine Überschrift hinzu"""
        formatted_content = self._parse_inline_formatting(content)
        element = ParsedElement(
            element_type='heading',
            content=formatted_content,
            level=level
        )
        self.document.add_element(element)
    
    def _add_paragraph(self, content: str):
        """Fügt einen Absatz hinzu"""
        formatted_content = self._parse_inline_formatting(content)
        element = ParsedElement(
            element_type='paragraph',
            content=formatted_content
        )
        self.document.add_element(element)
    
    def _add_list(self, list_items: List[Dict], ordered: bool):
        """Fügt eine Liste hinzu"""
        element = ParsedElement(
            element_type='list',
            content=list_items,
            metadata={'ordered': ordered}
        )
        self.document.add_element(element)
    
    def _add_code_block(self):
        """Fügt einen Code-Block hinzu"""
        code_text = '\n'.join(self.code_block_lines)
        element = ParsedElement(
            element_type='code_block',
            content=code_text,
            language=self.code_block_language
        )
        self.document.add_element(element)
        
        # Reset
        self.code_block_lines = []
        self.code_block_language = None
    
    def _add_quote(self, content: str):
        """Fügt ein Zitat hinzu"""
        formatted_content = self._parse_inline_formatting(content)
        element = ParsedElement(
            element_type='quote',
            content=formatted_content
        )
        self.document.add_element(element)
    
    def _add_horizontal_rule(self):
        """Fügt eine horizontale Linie hinzu"""
        element = ParsedElement(
            element_type='hr',
            content=None
        )
        self.document.add_element(element)
    
    def _add_table(self):
        """Fügt eine Tabelle hinzu"""
        element = ParsedElement(
            element_type='table',
            content={
                'headers': self.table_headers,
                'rows': self.table_rows
            }
        )
        self.document.add_element(element)
        
        # Reset
        self.table_headers = []
        self.table_rows = []


# Utility-Funktion für einfachen Zugriff
def parse_markdown(markdown_text: str) -> ParsedDocument:
    """
    Convenience-Funktion zum Parsen von Markdown
    
    Args:
        markdown_text: Markdown-formatierter Text
        
    Returns:
        ParsedDocument mit geparste Elementen
    """
    parser = MarkdownParser()
    return parser.parse(markdown_text)
