import requests 
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urldefrag, urlparse
from collections import deque
from urllib.robotparser import RobotFileParser 
import sys
import time 

USER_AGENT = "mini-crawler (learning project)"
DEFAULT_START_URL = "https://mosa-tea.com"
USAGE = "Usage: python3 crawler.py https://example.com"

class Crawler:
    def __init__(self, start_url):
        self.start_url = start_url.rstrip("/")
        self.to_visit = deque([(self.start_url, 0)])
        self.seen = set()
        self.queued = {self.start_url}

        parsed = urlparse(self.start_url)
        self.netloc = parsed.netloc 
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
        self.robots = RobotFileParser()
        self.robots.set_url(robots_url)
        try:
            self.robots.read()
        except Exception as e:
            print("Couldn't read robots.txt:", e)
        robots_crawl_delay = self.robots.crawl_delay(USER_AGENT)
        if robots_crawl_delay is None:
            robots_crawl_delay = 0.5
        self.crawl_delay = max(robots_crawl_delay, 0.5)
        
    def allowed(self, url):
        return self.robots.can_fetch(USER_AGENT, url)
    
    def fetch(self, url):
        try:
            response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=10)
            response.raise_for_status()
            content_type = response.headers.get("Content-Type", "")
            if "text/html" not in content_type.lower():
                print("Skipping non-HTML", url, content_type)
                return ""
            return response.text
        except requests.RequestException as e: 
            print("Failed: ", url, e)
            return ""
    
    def extract_links(self, html):
        soup = BeautifulSoup(html, "html.parser")
        links = []
        for a in soup.find_all("a"):
            href = a.get("href")
            if href:
                links.append(href)
        return links
    
    def crawl(self, max_pages = 10, max_depth = 2):
        while self.to_visit and len(self.seen) < max_pages:
            url, curr_depth = self.to_visit.popleft()
            if url in self.seen:
                continue
            if not self.allowed(url): 
                print("Blocked by robots.txt:", url)
                continue
            self.seen.add(url)
            print("Visiting", url, "depth", curr_depth)
            html = self.fetch(url)
            time.sleep(self.crawl_delay)
            if curr_depth >= max_depth:
                continue
            for link in self.extract_links(html):
                full_url = urljoin(url, link)
                full_url = urldefrag(full_url).url.rstrip("/")
                if urlparse(full_url).netloc == self.netloc and full_url not in self.queued:
                    self.queued.add(full_url)
                    self.to_visit.append((full_url, curr_depth + 1))

def parse_start_url(argv):
    if len(argv) > 2:
        print(USAGE)
        sys.exit(1)
    raw = argv[1] if len(argv) == 2 else DEFAULT_START_URL
    parsed = urlparse(raw)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        print(USAGE)
        sys.exit(1)
    return raw

if __name__ == "__main__":
    crawler = Crawler(parse_start_url(sys.argv))
    crawler.crawl(max_pages=10, max_depth=2)
    
