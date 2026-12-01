# slicing
b = "abhijit"
print(b[2:4])
# Note: The first character has index 0.
#upper/lower case
a="hello world"
print(a.upper())
print(a.lower())
print(a.strip())#remove whitespace
print(a.replace("hello", "abhi"))#replace string
print(a.split())
#string format
age = 36
txt = f"My name is John, I am {age}"
print(txt)
# Placeholders and Modifiers
# A placeholder can contain variables, operations, functions, and modifiers to format the value.
price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)