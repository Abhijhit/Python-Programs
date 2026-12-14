class MyException(Exception):
    pass

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if a > b:
        print("First number is larger")
    elif a < b:
        print("First number is smaller")
    else:
        print("Both numbers are equal")

except MyException:
    print("Error occurred")