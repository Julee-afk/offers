from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import tempfile
import os
import json

class GeminiService:
    """
    Service für die Integration von Google Gemini API
    - Analyse von Kundenanfragen und Website-Informationen
    - Erstellung von maßgeschneiderten Angebotsbeschreibungen (1-2 Seiten) mit Markdown-Formatierung
    - Bildgenerierung mit Imagen
    """
    
    def __init__(self, api_key):
        """
        Initialisiert den Gemini Service
        
        Args:
            api_key: Google Gemini API Key
        """
        self.client = genai.Client(api_key=api_key)
        self.text_model = "gemini-2.0-flash-exp"
        self.image_model = "gemini-2.5-flash-image"
    
    def generate_offer(self, customer_request, client_info, contractor_info, 
                       project_title, contact_person):
        """
        Generiert eine Angebotsbeschreibung basierend auf den Eingaben
        
        Args:
            customer_request: Die Anfrage des Kunden
            client_info: Informationen über den Auftraggeber (aus Web-Scraping)
            contractor_info: Informationen über VerumVita (aus Web-Scraping)
            project_title: Titel des Projekts
            contact_person: Ansprechpartner
            
        Returns:
            Dictionary mit strukturierter Angebotsbeschreibung (inkl. Markdown-Formatierung)
        """
        
        # Prompt für die Angebotsbeschreibung
        prompt = f"""
Du bist ein Experte für die Erstellung professioneller Angebotsbeschreibungen.

AUFGABE:
Erstelle eine präzise, professionelle BESCHREIBUNG des Angebots, das VerumVita® liefern kann. 
WICHTIG: Dies ist KEINE vollständige Angebotsvorlage, sondern eine kompakte Beschreibung der Leistungen 
und Möglichkeiten, die in einem persönlichen Gespräch detailliert werden.

MAXIMALE LÄNGE: 1-2 DIN A4 Seiten (kompakt und präzise)

KUNDENANFRAGE:
{customer_request}

INFORMATIONEN ÜBER DEN AUFTRAGGEBER (Kunde):
Firma: {client_info.get('title', 'Nicht verfügbar')}
Beschreibung: {client_info.get('description', 'Nicht verfügbar')}
Über das Unternehmen: {client_info.get('about', 'Nicht verfügbar')}
Website-Inhalt (Auszug): {client_info.get('content', '')[:1000]}

INFORMATIONEN ÜBER VERUMVITA® (Auftragnehmer):
Firma: {contractor_info.get('title', 'VerumVita®')}
Beschreibung: {contractor_info.get('description', 'Nicht verfügbar')}
Leistungen: {', '.join(contractor_info.get('services', [])[:10])}
Über VerumVita: {contractor_info.get('about', 'Nicht verfügbar')}

❌ WICHTIGE AUSSCHLÜSSE - VerumVita® bietet NICHT an:
- Gesundheits-Checks (Blutdruckmessung, Körperanalyse, medizinische Messungen)
- Medizinische Dienstleistungen oder Diagnostik
- Physiotherapeutische Behandlungen
- Ernährungsberatung im medizinischen Sinne
- Individuelle Gesundheitstests oder Screenings

✅ Stattdessen fokussiert sich VerumVita® auf:
- Strategische Beratung und Konzeptentwicklung
- Workshops und Schulungen
- Change Management und Organisationsentwicklung
- Gesundheitsmanagement auf strategischer Ebene
- Präventive Maßnahmen durch Bildung und Befähigung (nicht durch medizinische Tests)

PROJEKTTITEL: {project_title}
ANSPRECHPARTNER: {contact_person}

ANFORDERUNGEN FÜR DIE ANGEBOTSBESCHREIBUNG:
1. Kurze, prägnante Einleitung (1-2 Absätze)
2. Beschreibung der möglichen Leistungen (3-5 Kernpunkte mit je 1-2 Sätzen)
   - NUR Leistungen anbieten, die explizit in den VerumVita®-Informationen erwähnt werden
   - KEINE medizinischen oder diagnostischen Leistungen erfinden
   - WICHTIG: Die Leistungen müssen DIREKT auf die spezifische Kundenanfrage Bezug nehmen
   - Zeige, dass du die Anfrage verstanden hast und konkret darauf eingehst
3. Kurze Beschreibung des Lösungsansatzes (spezifisch für diese Anfrage)
4. Hinweis auf separates Angebot für konkrete Preise
5. Einladung zum persönlichen Gespräch für Details

⚠️ WICHTIG - KEINE PREISE UND KEINE ZEITANGABEN:
- Es werden KEINE konkreten Preise, Preisspannen oder Investitionsrahmen genannt
- Es werden KEINE Zeitangaben genannt (keine "4-8 Wochen", keine "2-3 Monate", etc.)
- Alle Zahlen, Kosten und Zeitpläne werden in einem separaten Angebot kommuniziert
- Stattdessen: Hinweis darauf, dass ein individuelles Angebot erstellt wird

⭐ PROFESSIONELLER EINDRUCK durch Kundenzentrierung:
- Zeige explizit, dass du die spezifische Kundenanfrage verstanden hast
- Nimm konkret Bezug auf die in der Anfrage genannten Punkte
- Vermeide generische Formulierungen
- Dies schafft Vertrauen und wirkt professionell

AUSGABEFORMAT (JSON mit Markdown-Formatierung):
{{
  "introduction": "# Angebotsbeschreibung\\n\\nPrägnante Einleitung (max. 2-3 Sätze), die Verständnis für die Kundenanforderungen zeigt.",
  "capabilities": [
    "**Kernkompetenz 1**: Kurze Beschreibung (1-2 Sätze) - NUR reale VerumVita® Leistungen",
    "**Kernkompetenz 2**: Kurze Beschreibung (1-2 Sätze) - NUR reale VerumVita® Leistungen",
    "**Kernkompetenz 3**: Kurze Beschreibung (1-2 Sätze) - NUR reale VerumVita® Leistungen"
  ],
  "approach": "## Unser Lösungsansatz\\n\\nBeschreibung des methodischen Vorgehens (3-4 Sätze, kompakt) - spezifisch auf diese Kundenanfrage zugeschnitten",
  "investment_range": "## Individuelles Angebot\\n\\nGerne erstellen wir für Sie ein detailliertes, auf Ihre Anforderungen zugeschnittenes Angebot mit konkreten Preisen.\\n\\n_Die Kalkulation erfolgt individuell nach dem persönlichen Abstimmungsgespräch._",
  "call_to_action": "## Nächste Schritte\\n\\nGerne stellen wir Ihnen unser Konzept in einem **persönlichen Gespräch** vor und erarbeiten gemeinsam eine maßgeschneiderte Lösung.\\n\\nWir freuen uns auf Ihre Rückmeldung!",
  "summary": "Kompakte Zusammenfassung für die Vorschau (3-4 Sätze)"
}}

WICHTIG:
- KOMPAKT und PRÄZISE schreiben (max. 1-2 DIN A4 Seiten)
- Nutze Markdown-Formatierung (**, ##, *, _) für bessere Strukturierung
- NUR Leistungen anbieten, die VerumVita® tatsächlich erbringt (siehe VerumVita-Informationen)
- KEINE medizinischen/diagnostischen Services erfinden
- KEINE konkreten Preise, Preisspannen oder Investitionsrahmen nennen
- KEINE Zeitangaben (keine Wochen, Monate, oder Dauern)
- Die Leistungen müssen DIREKT die spezifische Kundenanfrage aufgreifen
- Zeige, dass du verstehst, was der Kunde konkret möchte
- Vermeide generische Standard-Antworten
- Hinweise auf individuelles Angebot mit konkreten Preisen nach persönlichem Gespräch
- Fokus auf Beschreibung der MÖGLICHKEITEN, nicht auf fertige Details
- Professionell, aber einladend formulieren
- Antworte NUR mit dem JSON-Objekt, ohne zusätzlichen Text
"""
        
        try:
            # Gemini-Anfrage
            response = self.client.models.generate_content(
                model=self.text_model,
                contents=[prompt]
            )
            
            # Response verarbeiten
            response_text = response.text.strip()
            
            # JSON extrahieren (falls Markdown-Codeblöcke verwendet werden)
            if "```json" in response_text:
                response_text = response_text.split("```json")[1].split("```")[0].strip()
            elif "```" in response_text:
                response_text = response_text.split("```")[1].split("```")[0].strip()
            
            # JSON parsen
            offer_data = json.loads(response_text)
            
            return offer_data
            
        except json.JSONDecodeError as e:
            print(f"Fehler beim Parsen der JSON-Antwort: {e}")
            print(f"Response: {response_text}")
            
            # Fallback-Angebot
            return self._create_fallback_offer(project_title, contact_person)
        
        except Exception as e:
            print(f"Fehler bei der Angebotserstellung: {e}")
            return self._create_fallback_offer(project_title, contact_person)
    
    def generate_image(self, project_title, style="Professionell/Business"):
        """
        Generiert ein passendes Titelbild für das Angebot mit Gemini Imagen
        
        Args:
            project_title: Titel des Projekts
            style: Gewünschter Stil des Bildes
            
        Returns:
            Pfad zum generierten Bild oder None
        """
        
        # Style-Mapping für bessere Prompts
        style_prompts = {
            "Professionell/Business": "A high-resolution, professional business photograph with a modern office or business setting. Clean, corporate aesthetic with soft lighting. Minimalist and sophisticated.",
            "Minimalistisch": "A minimalist composition with significant negative space, clean lines, and simple geometric shapes. Soft, subtle lighting. Modern and elegant.",
            "Modern": "A contemporary, stylish scene with vibrant colors and dynamic composition. Modern technology or workspace elements. Professional lighting.",
            "Kreativ": "A creative, artistic composition with unique perspective and interesting visual elements. Colorful and engaging, while maintaining professional quality."
        }
        
        base_style = style_prompts.get(style, style_prompts["Professionell/Business"])
        
        # Prompt für die Bildgenerierung
        image_prompt = f"""
Create a professional header image for a business proposal titled "{project_title}".

Style: {base_style}

The image should:
- Be suitable for a business document header
- Convey professionalism and trustworthiness
- Use a color palette that includes green (#43AE61) and gray (#5D646C) tones where appropriate
- Be abstract or symbolic rather than literal
- Have space for text overlay if needed
- Be in landscape format (16:9)

The image should not contain:
- Any text or letters
- Faces of people
- Specific company logos

Focus on creating a clean, modern, and professional visual that would be appropriate for a high-quality business proposal.
"""
        
        try:
            # Bild mit Gemini generieren
            response = self.client.models.generate_content(
                model=self.image_model,
                contents=[image_prompt],
                config=types.GenerateContentConfig(
                    response_modalities=['Image']
                )
            )
            
            # Bild aus Response extrahieren
            for part in response.candidates[0].content.parts:
                if part.inline_data is not None:
                    # Bild speichern
                    image = Image.open(BytesIO(part.inline_data.data))
                    
                    # Temporäre Datei erstellen
                    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.png')
                    image_path = temp_file.name
                    temp_file.close()
                    
                    # Bild speichern
                    image.save(image_path, 'PNG')
                    
                    print(f"✓ Bild erfolgreich generiert: {image_path}")
                    return image_path
                
                elif part.text is not None:
                    print(f"Gemini Text-Response: {part.text}")
            
            print("⚠ Keine Bilddaten in der Response gefunden")
            return None
            
        except Exception as e:
            print(f"Fehler bei der Bildgenerierung: {e}")
            return None
    
    def _create_fallback_offer(self, project_title, contact_person):
        """
        Erstellt ein Fallback-Angebot falls die KI-Generierung fehlschlägt
        """
        return {
            "introduction": f"# Angebotsbeschreibung\n\nSehr geehrte(r) {contact_person},\n\nvielen Dank für Ihre Anfrage zum Projekt '{project_title}'. Nachfolgend beschreiben wir, wie wir Sie unterstützen können.",
            "capabilities": [
                "**Bedarfsanalyse**: Umfassende Analyse Ihrer Anforderungen und Projektziele",
                "**Lösungsentwicklung**: Entwicklung einer maßgeschneiderten Strategie",
                "**Professionelle Umsetzung**: Implementierung durch unser erfahrenes Team",
                "**Kontinuierliche Betreuung**: Support während des gesamten Projektverlaufs"
            ],
            "approach": "## Unser Lösungsansatz\n\nWir arbeiten nach einem strukturierten Vorgehen: Von der initialen Bedarfsanalyse über die Konzeption bis zur Umsetzung begleiten wir Sie partnerschaftlich. Dabei legen wir besonderen Wert auf Transparenz und enge Abstimmung.",
            "investment_range": "## Individuelles Angebot\n\nGerne erstellen wir für Sie ein detailliertes, auf Ihre Anforderungen zugeschnittenes Angebot mit konkreten Preisen.\n\n_Die Kalkulation erfolgt individuell nach dem persönlichen Abstimmungsgespräch._",
            "call_to_action": "## Nächste Schritte\n\nGerne stellen wir Ihnen unser Konzept in einem **persönlichen Gespräch** vor und erarbeiten gemeinsam eine maßgeschneiderte Lösung.\n\nWir freuen uns auf Ihre Rückmeldung!",
            "summary": f"Angebotsbeschreibung für {project_title}: Wir bieten eine professionelle Lösung basierend auf unserer Expertise. Nach einem persönlichen Gespräch können wir ein detailliertes Angebot mit konkreten Preisen erstellen."
        }
