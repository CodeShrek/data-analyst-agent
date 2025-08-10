import requests
from bs4 import BeautifulSoup
import pandas as pd
from typing import Optional
import re

class WebScraper:
    @staticmethod
    def scrape_wikipedia_table(url: str, table_index: int = 0) -> Optional[pd.DataFrame]:
        """Scrape a table from Wikipedia"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            tables = soup.find_all('table', {'class': 'wikitable'})
            
            if not tables or table_index >= len(tables):
                return None
                
            # Clean up superscripts and citations
            for sup in tables[table_index].find_all('sup'):
                sup.decompose()
                
            return pd.read_html(str(tables[table_index]))[0]
            
        except Exception as e:
            print(f"Scraping failed: {e}")
            return None

    @staticmethod
    def extract_url_from_text(text: str) -> Optional[str]:
        """Extract URL from question text"""
        url_pattern = r'https?://[^\s]+'
        match = re.search(url_pattern, text)
        return match.group(0) if match else None