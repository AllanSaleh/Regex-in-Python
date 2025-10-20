import re #Importing the Regex package (Regular Expressions)

# re.search() - finds the FIRST match in the text and returns a match object

sample = "I love Python programming. Python is awesome for data science"

python = re.search("Python", sample)
# Syntax: re.search(pattern, text_we_search)

print(python)

# unpack match object with .group()
print(python.group()) #Shows the text we matched
print(python.start()) #returns the start index
print(python.end()) #returns the end index
print(python.span()) #returns a Tuple with both the start and the end index


java_match = re.search("Java", sample)
print(java_match) #Returns None if there is no match

def search_string(text):
  response = input("What would you like to search for?")
  my_match = re.search(response, text)
  try:
    print(f"Found {my_match.group()} starting at index {my_match.start()}")
  except:
    print("No match found")

search_string(sample)

# 1. search() - find the first instance of a pattern in a text, return a match object

# 2. findall() - finds all occurrences of a pattern, returns a list of strings

# 3. match() - Check if text starts with specific pattern and returns a match object

#2. sub() - find and replace text (more powerful version of .replace())