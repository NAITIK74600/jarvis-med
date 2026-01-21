"""
News Service - Real-time news headlines and articles
"""

import requests
import os
from datetime import datetime

class NewsService:
    """Get news from NewsAPI"""
    
    def __init__(self):
        """Initialize news service"""
        self.api_key = os.getenv('NEWS_API_KEY', 'demo_key')
        self.base_url = "https://newsapi.org/v2/top-headlines"
    
    def get_headlines(self, topic=None, category='health'):
        """
        Get news headlines
        
        Args:
            topic: Specific topic to search for
            category: News category (health, science, technology, business)
        
        Returns:
            str: News headlines
        """
        try:
            if self.api_key != 'demo_key' and topic:
                # Real API call
                params = {
                    'apiKey': self.api_key,
                    'q': topic,
                    'language': 'en',
                    'pageSize': 5
                }
                
                response = requests.get(self.base_url, params=params, timeout=5)
                
                if response.status_code == 200:
                    data = response.json()
                    articles = data.get('articles', [])
                    
                    if articles:
                        news_text = f"📰 Top News about '{topic}':\n\n"
                        for i, article in enumerate(articles[:5], 1):
                            title = article.get('title', 'No title')
                            source = article.get('source', {}).get('name', 'Unknown')
                            news_text += f"{i}. {title}\n   Source: {source}\n\n"
                        return news_text
                    else:
                        return self._get_demo_news(topic or category)
                else:
                    return self._get_demo_news(topic or category)
            else:
                return self._get_demo_news(topic or category)
                
        except Exception as e:
            print(f"News API error: {e}")
            return self._get_demo_news(topic or category)
    
    def _get_demo_news(self, topic):
        """Return demo news headlines"""
        
        medical_news = [
            {
                'title': 'Breakthrough in Cancer Immunotherapy Shows Promising Results',
                'source': 'Medical News Today',
                'time': '2 hours ago'
            },
            {
                'title': 'New AI Tool Detects Early Signs of Alzheimer\'s Disease',
                'source': 'Nature Medicine',
                'time': '5 hours ago'
            },
            {
                'title': 'FDA Approves Novel Treatment for Rare Genetic Disorder',
                'source': 'FDA News',
                'time': '1 day ago'
            },
            {
                'title': 'Clinical Trial Results: Drug Shows 85% Efficacy in Phase 3',
                'source': 'The Lancet',
                'time': '2 days ago'
            },
            {
                'title': 'mRNA Technology Expands Beyond COVID-19 Vaccines',
                'source': 'Science Daily',
                'time': '3 days ago'
            }
        ]
        
        news_text = f"📰 Latest Medical & Health News:\n\n"
        for i, article in enumerate(medical_news, 1):
            news_text += f"{i}. {article['title']}\n"
            news_text += f"   {article['source']} • {article['time']}\n\n"
        
        news_text += "\nNote: Using demo headlines. Set NEWS_API_KEY for real-time news."
        
        return news_text
    
    def get_medical_news(self):
        """Get medical and pharmaceutical news"""
        return self.get_headlines(category='health')
    
    def get_tech_news(self):
        """Get technology news"""
        return self.get_headlines(category='technology')
    
    def search_news(self, query):
        """
        Search news articles
        
        Args:
            query: Search query
        
        Returns:
            str: Search results
        """
        return self.get_headlines(topic=query)
    
    def get_trending(self):
        """Get trending news topics"""
        trending = """📈 Trending in Medical Research:
        
1. Artificial Intelligence in Drug Discovery
2. CRISPR Gene Editing Advances
3. Personalized Medicine & Genomics
4. Novel Cancer Treatments
5. Mental Health Innovations

These topics are generating significant research interest."""
        
        return trending
