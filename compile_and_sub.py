import re
# Compile allows us to store frequently used patterns so we dont have to keep rewriting them

some_text = "Thi si s some text here are some nums: 12345"
other_text = "This is the other num: 90048, 985674231"

num = re.findall(r"\d+", some_text)
num2 = re.findall(r"\d+", other_text)

print(num)
print(num2)


number_pattern = re.compile(r"\d+") #More efficient for the programmer AND the program itself

# syntax: re.findall(pattern, test_string)
# syntax for compile pattern: pattern.findall(test_string)


nums = number_pattern.findall(some_text)
nums2 = number_pattern.findall(other_text)

print(nums, nums2)

# =============== .sub() - allows us to replace things that fit a pattern with something specific

# Syntax: re.sub(sub_out, sub_in, text)

message = "I love cats and cats love me"

# Replace all cats with dogs
true_message = re.sub("cat", "dog", message)
print(true_message)

# Replace first 6 digits in a phone number with ******
my_phone = "Call me at: 887-889-1245"
protected = re.sub(r"\d{3}-\d{3}","***-***", my_phone)
print(protected)

my_email = "Email me at: Ed-Johnny@gmail.com"
protected_email = re.sub(r"\w+\-\w+", "*****.*****", my_email)
print(protected_email)

too_many_spaces = "This     is some      weird               text!"
cleaned = re.sub(r"\s+", " ", too_many_spaces)
print(cleaned)