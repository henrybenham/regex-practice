import re
text = "line1\nline2\nline3"
print(re.findall(r"^line\d$", text, re.MULTILINE))
