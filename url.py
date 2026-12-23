import re
urls = re.findall(r"https?://[^\s]+", "Visit https://example.com and http://test.org")
print(urls)
