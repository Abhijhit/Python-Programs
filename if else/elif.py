"""
The elif keyword is Python's way of saying "if the previous conditions were not true, then try this condition".

The elif keyword allows you to check multiple expressions for True and execute a block of code as soon as one of the conditions evaluates to True.
"""
# a = 33
# b = 34
# if a>b:
#     print("a is greater")
# elif a == b:
#     print("a is equal to b")
# elif b>a:
#     print("b is greater than a")

# example user input
# score=int(input("score :"))

# if score >=90:
#     print("Grade: A")
# elif score >=80:
#     print("Grade: B")
# elif score >=70:
#     print("Grade: C")
# elif score >=60:
#     print("Grade: D")
# else:
#     print("fail")

# This is more efficient than using multiple separate if statements because Python stops checking once it finds a true condition. 
username = "Emil"

if len(username)>0:
    print(f"welcome,{username}!")
else:
    print("error")

# Practical Examples
# Ternary operators 
# Q.Finding the maximum of two numbers:
x=15
y=20
max = x if x>y else y
print("max value :",max)
# Q Setting a default value:
username= ""
displayname=username if username else "guest"
print("welcome",displayname)