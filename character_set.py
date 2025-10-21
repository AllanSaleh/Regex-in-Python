# Character sets allows us to create our own metacharacters, to specify what we are looking for

import re

# Character sets use square brackets [whatever characters we want]

text = "Product codes: A123, B456, C789, a111"

# grabbing codes with \w
codes = re.findall(r"\w+", text)
print(codes)

# Using a character set we can refine our search
specific_codes = re.findall(r"[A-z]\d{3}", text)
print(specific_codes)

# Target alphabetical words
words = re.findall(r"[A-z]+", text)
print(words)

# [!-~]

# Numbers ranges [0-9] behaves like \d
numbers = re.findall(r"[0-9]+", text)
print(numbers)

# Partial number range [0-5]
low_num = re.findall(r"[0-5]\d+", text)
print(low_num)

# ================= Common Character Sets ================

phone_data = "Call 555-123-4567 or (999)-888-7777"
digits = re.findall(r"[0-9()-]+", phone_data)
print(digits)

# includes: alphabet, nums, -, _, ., +
# followed by @
# followed by alphabet, _
#followed by 2-3 char extension

email = re.compile(r"[A-z0-9._+-]+@[A-z_]+\.[A-z]{2,3}")

my_email = "My email: allanA999_c@gmail.com"

email_match = email.search(my_email)
print(email_match.group())