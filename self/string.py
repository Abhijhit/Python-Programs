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
 #code challenge Create a variable txt with the value "Hello, World!"
# Print the characters from index 2 to 5 (slicing)
# Print txt converted to upper case
# Create a variable name with the value "Python"
# Use an f-string to print "I love Python" using the name variable
# Create the variable
txt="Hello, World!"
# Print characters from index 2 to 5
print(txt[2:5])
# Print in upper case
print(txt.upper())
# Create the name variable
name="Python"
# Print using an f-string
print(f"I love {name}")
