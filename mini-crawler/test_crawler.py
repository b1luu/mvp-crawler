import unittest
from unittest.mock import MagicMock, patch
from crawler import Crawler


class TestCrawlerFetch(unittest.TestCase):
    def setUp(self):
        # Patch RobotFileParser.read so tests don't make real network calls
        with patch("crawler.RobotFileParser.read"):
            self.crawler = Crawler("https://example.com")

    def test_fetch_returns_empty_for_non_html(self):
        # TODO:
        # 1. Create a fake response (MagicMock) with:
        #    - headers = {"Content-Type": "application/pdf"}
        #    - text = "%PDF-1.4 fake pdf content"
        # 2. Patch "crawler.requests.get" to return that fake response
        # 3. Call self.crawler.fetch("https://example.com/menu.pdf")
        # 4. Assert the result is ""
        pass


if __name__ == "__main__":
    unittest.main()
