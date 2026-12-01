import requests 
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urldefrag, urlparse

class Crawler:
    def __init__(self, start_url):
        self.start_url = start_url
        self.to_visit = [start_url]
        self.seen = set()
        
    def fetch(self, url):
        response = requests.get(url)
        return response.text
    
    def extract_links(self, html):
        soup = BeautifulSoup(html, "html.parser")
        links = []
        for a in soup.find_all("a"):
            href = a.get("href")
            if href:
                links.append(href)
        return links
    
    def crawl(self, max_pages = 10):
        while self.to_visit and len(self.seen) < max_pages:
            url = self.to_visit.pop(0)
            if url in self.seen:
                continue
            self.seen.add(url)
            print("Visiting", url)
            
            html = self.fetch(url)
            for link in self.extract_links(html):
                full_url = urljoin(url, link)
                full_url = urldefrag(full_url).url
                if urlparse(full_url).netloc == urlparse(self.start_url).netloc and full_url not in self.seen:
                    self.to_visit.append(full_url)
            
        
crawler = Crawler("https://mosa-tea.com")
crawler.crawl()
        
