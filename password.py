import re
def strong(pw):
    return bool(re.match(r"^(?=.*[A-Z])(?=.*\d).{8,}$", pw))
print(strong("Password1"))
