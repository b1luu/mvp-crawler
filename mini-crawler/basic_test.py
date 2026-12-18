import crawler as crawler_module
from crawler import Crawler

# A test is really just:
# 1. Arrange (set up inputs)
# 2. Act     (call the function you want to test)
# 3. Assert  (check that the output matches what you expect)

crawler = Crawler("https://example.com")

# Test 1: extract_links pulls hrefs from <a> tags
html = '<a href="/about">About</a><a href="/contact">Contact</a>'
links = crawler.extract_links(html)
assert links == ["/about", "/contact"], f"Expected ['/about', '/contact'], got {links}"

# Test 2: start_url strips trailing slash
crawler2 = Crawler("https://example.com/")
assert crawler2.start_url == "https://example.com"

# Test 3: fetch should return "" for non-HTML responses (like a PDF)
class FakeResponse:
    headers = {"Content-Type": "application/pdf"}
    text = "%PDF-1.4 fake pdf content"

    def raise_for_status(self):
        pass

def fake_get(url, headers=None, timeout=None):
    return FakeResponse()

crawler_module.requests.get = fake_get

# TODO: call crawler.fetch("https://example.com/menu.pdf")
# and assert that the result is ""

print("All basic tests passed!")
