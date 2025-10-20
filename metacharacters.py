import re

text = "Contact u0gs at info11@company.com or call 555-0123"

# ================= Metacharacters =====================

# \d - finds any digits (0 - 9)
single_digit = re.search(r"\d", text)
print(single_digit.group())

# \w - finds any word character (letters, digits, underscores)
word_match = re.search(r"\w", text)
print(word_match.group())

# \s - finds any whitespace (spaces, tabs, newlines)
white_space_match = re.search(r"\s", text)
print(white_space_match)

# . - Wildcard that will return any character
any_char_match = re.search(r'.', text)
print(any_char_match.group())

# ================== Quantifiers ======================

# + means "one or more"
# finding running digits
# \d+
first_num = re.search(r"\d+", text)
print(first_num.group())

# findall() - returns a list of all occurrences of text that match our pattern
all_nums = re.findall(r"\d+", text)
print(all_nums)

# \w+: what do we expect to get when we use .findall()
all_words = re.findall(r"\w+", text)
print(all_words)

# Finding 0g
words_and_numbers = re.findall(r'\d+\w', text)
print(words_and_numbers)


text = "Contact us at info11@company.com or call 555-0123"


# Find digits that repeat exactly three times
three_digits = re.findall(r"\d{3}", text)
print(three_digits)

# \b - word boundary
three_digits_exactly = re.findall(r"\b\d{3}\b", text)
print(three_digits_exactly)

# Find last four digits in the phone-number
last_four = re.findall(r'\d{4}', text)
print(last_four)

# ============= {n, m} "Between n and m repeats"

id_text = "Employees: ID001, ID12345, ID45, ID7"
long_id = re.findall(r"\w{2}\d{3,5}", id_text)
print(long_id)