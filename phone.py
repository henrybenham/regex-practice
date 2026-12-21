import re
text = "Call +880 1234 567890"
print(re.findall(r"\+?\d[\d\s-]{7,}\d", text))
