import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time

class WebScraper:
    """
    Web-Scraper für die Extraktion von Informationen aus Websites
    von Auftraggeber und Auftragnehmer
    """
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def scrape_website(self, url, max_pages=3):
        """
        Extrahiert relevante Informationen von einer Website
        
        Args:
            url: Die zu scrapende URL
            max_pages: Maximale Anzahl von Unterseiten (Standard: 3)
            
        Returns:
            Dictionary mit extrahierten Informationen
        """
        try:
            info = {
                'url': url,
                'title': '',
                'description': '',
                'services': [],
                'about': '',
                'contact': {},
                'keywords': [],
                'content': ''
            }
            
            # Hauptseite scrapen
            main_content = self._scrape_page(url)
            if not main_content:
                return info
            
            soup = BeautifulSoup(main_content, 'html.parser')
            
            # Titel extrahieren
            title_tag = soup.find('title')
            if title_tag:
                info['title'] = title_tag.get_text().strip()
            
            # Meta-Description
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            if meta_desc and meta_desc.get('content'):
                info['description'] = meta_desc['content'].strip()
            
            # Keywords
            meta_keywords = soup.find('meta', attrs={'name': 'keywords'})
            if meta_keywords and meta_keywords.get('content'):
                info['keywords'] = [k.strip() for k in meta_keywords['content'].split(',')]
            
            # Hauptinhalt extrahieren
            info['content'] = self._extract_main_content(soup)
            
            # Leistungen/Services extrahieren
            info['services'] = self._extract_services(soup)
            
            # Über-uns Informationen
            info['about'] = self._extract_about_section(soup)
            
            # Kontaktinformationen
            info['contact'] = self._extract_contact_info(soup)
            
            # Zusätzliche relevante Unterseiten analysieren
            links = self._find_relevant_links(soup, url)
            for i, link in enumerate(links[:max_pages]):
                if i > 0:  # Pause zwischen Requests
                    time.sleep(1)
                
                page_content = self._scrape_page(link)
                if page_content:
                    page_soup = BeautifulSoup(page_content, 'html.parser')
                    
                    # Zusätzliche Inhalte sammeln
                    page_text = self._extract_main_content(page_soup)
                    if page_text:
                        info['content'] += '\n\n' + page_text
                    
                    # Weitere Services sammeln
                    page_services = self._extract_services(page_soup)
                    info['services'].extend(page_services)
            
            # Duplikate entfernen
            info['services'] = list(set(info['services']))
            
            # Inhalt kürzen falls zu lang
            if len(info['content']) > 5000:
                info['content'] = info['content'][:5000] + '...'
            
            return info
            
        except Exception as e:
            print(f"Fehler beim Scraping von {url}: {str(e)}")
            return {
                'url': url,
                'error': str(e),
                'title': '',
                'description': '',
                'services': [],
                'about': '',
                'contact': {},
                'keywords': [],
                'content': ''
            }
    
    def _scrape_page(self, url):
        """Lädt eine einzelne Seite"""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except Exception as e:
            print(f"Fehler beim Laden von {url}: {str(e)}")
            return None
    
    def _extract_main_content(self, soup):
        """Extrahiert den Hauptinhalt einer Seite"""
        # Nicht relevante Tags entfernen
        for tag in soup(['script', 'style', 'nav', 'footer', 'header', 'aside']):
            tag.decompose()
        
        # Hauptinhalt finden
        main_content = soup.find('main') or soup.find('article') or soup.find('div', class_=['content', 'main', 'main-content'])
        
        if main_content:
            text = main_content.get_text(separator=' ', strip=True)
        else:
            text = soup.get_text(separator=' ', strip=True)
        
        # Mehrfache Leerzeichen entfernen
        text = ' '.join(text.split())
        
        return text[:3000]  # Maximal 3000 Zeichen
    
    def _extract_services(self, soup):
        """Extrahiert Leistungen/Services aus der Seite"""
        services = []
        
        # Nach typischen Service-Sektionen suchen
        service_keywords = ['leistung', 'service', 'angebot', 'produkt', 'lösung']
        
        # Überschriften durchsuchen
        for heading in soup.find_all(['h2', 'h3', 'h4']):
            text = heading.get_text().strip()
            if any(keyword in text.lower() for keyword in service_keywords):
                # Nächste Liste oder Paragraphen finden
                next_element = heading.find_next_sibling(['ul', 'ol', 'p'])
                if next_element:
                    if next_element.name in ['ul', 'ol']:
                        items = next_element.find_all('li')
                        services.extend([item.get_text().strip() for item in items])
                    else:
                        services.append(next_element.get_text().strip())
        
        # Nach Listen mit Service-Items suchen
        for ul in soup.find_all(['ul', 'ol']):
            parent = ul.find_parent(['div', 'section'])
            if parent:
                parent_text = parent.get_text().lower()
                if any(keyword in parent_text for keyword in service_keywords):
                    items = ul.find_all('li')
                    services.extend([item.get_text().strip() for item in items[:10]])
        
        return [s for s in services if len(s) > 10 and len(s) < 200][:15]
    
    def _extract_about_section(self, soup):
        """Extrahiert Über-uns / About Informationen"""
        about_keywords = ['über uns', 'about', 'über', 'unternehmen', 'firma', 'wir']
        
        for heading in soup.find_all(['h1', 'h2', 'h3']):
            text = heading.get_text().lower().strip()
            if any(keyword in text for keyword in about_keywords):
                # Nächste Paragraphen sammeln
                content = []
                for sibling in heading.find_next_siblings(['p', 'div']):
                    sibling_text = sibling.get_text().strip()
                    if len(sibling_text) > 50:
                        content.append(sibling_text)
                    if len(' '.join(content)) > 500:
                        break
                
                if content:
                    return ' '.join(content)[:1000]
        
        return ''
    
    def _extract_contact_info(self, soup):
        """Extrahiert Kontaktinformationen"""
        contact = {
            'email': [],
            'phone': [],
            'address': []
        }
        
        # Text durchsuchen
        text = soup.get_text()
        
        # E-Mail-Adressen finden (vereinfachte Regex)
        import re
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
        contact['email'] = list(set(emails))[:3]
        
        # Telefonnummern finden (deutsche Formate)
        phones = re.findall(r'(?:\+49|0)\s*\d{2,5}[\s\/\-]*\d{3,}[\s\/\-]*\d{3,}', text)
        contact['phone'] = list(set(phones))[:3]
        
        # Kontakt-Sektion finden
        for section in soup.find_all(['div', 'section', 'footer']):
            section_text = section.get_text().lower()
            if 'kontakt' in section_text or 'contact' in section_text or 'impressum' in section_text:
                address_text = section.get_text(separator='\n', strip=True)
                # Nach Adressen-Mustern suchen
                address_lines = [line.strip() for line in address_text.split('\n') 
                                if len(line.strip()) > 5 and len(line.strip()) < 100]
                contact['address'] = address_lines[:5]
                break
        
        return contact
    
    def _find_relevant_links(self, soup, base_url):
        """Findet relevante interne Links für weitere Analyse"""
        relevant_keywords = ['leistung', 'service', 'angebot', 'produkt', 'über', 'about']
        links = []
        
        base_domain = urlparse(base_url).netloc
        
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            full_url = urljoin(base_url, href)
            
            # Nur interne Links
            if urlparse(full_url).netloc != base_domain:
                continue
            
            # Keine Anker-Links oder Downloads
            if '#' in full_url or any(ext in full_url.lower() for ext in ['.pdf', '.jpg', '.png', '.zip']):
                continue
            
            # Link-Text prüfen
            link_text = a_tag.get_text().lower()
            if any(keyword in link_text for keyword in relevant_keywords):
                if full_url not in links and full_url != base_url:
                    links.append(full_url)
        
        return links[:5]  # Maximal 5 zusätzliche Seiten
