import re
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Date: 2024-01-15")
if m:
    print(m.group(1), m.group(2), m.group(3))
