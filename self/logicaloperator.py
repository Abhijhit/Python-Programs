"""
and - Returns True if both statements are true
or - Returns True if one of the statements is true
not - Reverses the result, returns False if the result is true
Logical operators are used to combine conditional statements. Python has three logical operators:
"""
# a=500
# b=200
# c=300
# if a>b and c>b:
#     print("both conditions are true")

# # or  At least one condition must be true for the entire expression to be true.
# a=200
# b=300
# c=210
# if b>a or c<a :
#     print("at least one is true")
# #not used to reverse the result of the conditional statement.
# a=10
# b=5
# if not a<b:
#     print("b is small than a")

#combining and or not Python evaluates not first, then and, then or.
age = 25
is_student = False
has_discount_code = True

if (age<18 or age>65) and not is_student or has_discount_code:
    print("discount applies !")