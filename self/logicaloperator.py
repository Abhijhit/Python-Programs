"""
and - Returns True if both statements are true
or - Returns True if one of the statements is true
not - Reverses the result, returns False if the result is true
Logical operators are used to combine conditional statements. Python has three logical operators:
"""
a=500
b=200
c=300
if a>b and c>b:
    print("both conditions are true")

# or  At least one condition must be true for the entire expression to be true.
a=200
b=300
c=210
if b>a or c<a :
    print("at least one is true")
