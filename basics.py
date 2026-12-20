import re
text = "Email: a@b.com"
match = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
print(match.group() if match else None)
