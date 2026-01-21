"""
Web Automation - Browser control and web scraping for JARVIS
"""

import webbrowser
import requests
from bs4 import BeautifulSoup
import os

class WebAutomation:
    """Automate web tasks and scraping"""
    
    def __init__(self):
        """Initialize web automation"""
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def open_url(self, url):
        """
        Open URL in default browser
        
        Args:
            url: URL to open
        
        Returns:
            dict: Status
        """
        try:
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            webbrowser.open(url)
            
            return {
                'success': True,
                'message': f'Opened {url} in browser'
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Failed to open URL: {str(e)}'
            }
    
    def search_google(self, query):
        """
        Perform Google search
        
        Args:
            query: Search query
        
        Returns:
            dict: Search results
        """
        search_url = f'https://www.google.com/search?q={query}'
        self.open_url(search_url)
        
        return {
            'query': query,
            'url': search_url,
            'message': 'Opening Google search'
        }
    
    def scrape_webpage(self, url):
        """
        Scrape webpage content
        
        Args:
            url: URL to scrape
        
        Returns:
            dict: Scraped content
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic info
            title = soup.find('title')
            title_text = title.string if title else 'No title'
            
            # Extract text
            paragraphs = soup.find_all('p')
            text_content = ' '.join([p.get_text() for p in paragraphs[:5]])
            
            # Extract links
            links = soup.find_all('a', href=True)
            link_list = [link['href'] for link in links[:10]]
            
            return {
                'success': True,
                'url': url,
                'title': title_text,
                'content_preview': text_content[:500],
                'link_count': len(links),
                'top_links': link_list
            }
            
        except Exception as e:
            return {
                'success': False,
                'url': url,
                'error': str(e)
            }
    
    def download_file(self, url, save_path=None):
        """
        Download file from URL
        
        Args:
            url: File URL
            save_path: Where to save (optional)
        
        Returns:
            dict: Download status
        """
        try:
            # Get filename from URL if not provided
            if not save_path:
                filename = url.split('/')[-1] or 'downloaded_file'
                save_path = os.path.join('data/downloads', filename)
            
            # Create directory if needed
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            
            # Download
            response = self.session.get(url, stream=True, timeout=30)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            return {
                'success': True,
                'url': url,
                'save_path': save_path,
                'size_bytes': total_size
            }
            
        except Exception as e:
            return {
                'success': False,
                'url': url,
                'error': str(e)
            }
    
    def check_url_status(self, url):
        """
        Check if URL is accessible
        
        Args:
            url: URL to check
        
        Returns:
            dict: URL status
        """
        try:
            response = self.session.head(url, timeout=5, allow_redirects=True)
            
            return {
                'url': url,
                'status_code': response.status_code,
                'accessible': response.status_code == 200,
                'content_type': response.headers.get('content-type', 'unknown'),
                'redirected': len(response.history) > 0
            }
            
        except Exception as e:
            return {
                'url': url,
                'accessible': False,
                'error': str(e)
            }
    
    def extract_emails(self, url):
        """
        Extract email addresses from webpage
        
        Args:
            url: URL to scrape
        
        Returns:
            list: Found email addresses
        """
        import re
        
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            # Email regex pattern
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            emails = re.findall(email_pattern, response.text)
            
            # Remove duplicates
            unique_emails = list(set(emails))
            
            return {
                'url': url,
                'emails_found': len(unique_emails),
                'emails': unique_emails
            }
            
        except Exception as e:
            return {
                'url': url,
                'error': str(e),
                'emails': []
            }
    
    def get_page_metadata(self, url):
        """
        Extract metadata from webpage
        
        Args:
            url: URL to analyze
        
        Returns:
            dict: Page metadata
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            metadata = {
                'url': url,
                'title': soup.find('title').string if soup.find('title') else None,
                'description': None,
                'keywords': None,
                'author': None
            }
            
            # Extract meta tags
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            if meta_desc:
                metadata['description'] = meta_desc.get('content')
            
            meta_keywords = soup.find('meta', attrs={'name': 'keywords'})
            if meta_keywords:
                metadata['keywords'] = meta_keywords.get('content')
            
            meta_author = soup.find('meta', attrs={'name': 'author'})
            if meta_author:
                metadata['author'] = meta_author.get('content')
            
            return metadata
            
        except Exception as e:
            return {
                'url': url,
                'error': str(e)
            }
    
    def monitor_website(self, url, keywords):
        """
        Monitor website for specific keywords
        
        Args:
            url: URL to monitor
            keywords: List of keywords to look for
        
        Returns:
            dict: Monitoring results
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            content = response.text.lower()
            
            found_keywords = {}
            for keyword in keywords:
                count = content.count(keyword.lower())
                if count > 0:
                    found_keywords[keyword] = count
            
            return {
                'url': url,
                'monitored_keywords': keywords,
                'found': found_keywords,
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                'url': url,
                'error': str(e)
            }
    
    def batch_check_urls(self, urls):
        """
        Check multiple URLs
        
        Args:
            urls: List of URLs
        
        Returns:
            list: Status for each URL
        """
        results = []
        
        for url in urls:
            status = self.check_url_status(url)
            results.append(status)
        
        return {
            'total_urls': len(urls),
            'accessible': sum(1 for r in results if r.get('accessible')),
            'failed': sum(1 for r in results if not r.get('accessible')),
            'results': results
        }
