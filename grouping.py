import re

text = "Contact: Johnny Boy Doe <joe@example.com>"

# with groups - () allow us to set up multiple patterns within text
contact = re.search(r"Contact: ([A-z ]+) <(\w+@\w+\.\w{2,3})>", text)

print(contact.group(1))
print(contact.group(2))


# named groups
contact = re.search(r"Contact: (?P<name>[A-z ]+) <(?P<email>\w+@\w+\.\w{2,3})>", text)
print(contact.group("name"))
print(contact.group("email"))

# Sub groups to re-organize them
# Rearrange date format

date = "07/22/2026"

# Capture month, day, year into groups and then rearrange them using sub

new_format = re.sub(r"(?P<month>\d{2})/(?P<day>\d{2})/(?P<year>\d{4})", r"\g<year>-\g<month>-\g<day>", date)
# new_format = re.sub(r"(\d{2})/(\d{2})/(\d{4})", r"\3-\1-\2", date)

print(new_format)