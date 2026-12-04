from crawler import Crawler

print("Testing extract_links...")
html = '<a href="/menu">Menu</a> <a href="/about">About</a>'
c = Crawler("https://example.com")
print(c.extract_links(html))