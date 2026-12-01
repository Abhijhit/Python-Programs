# def abhi():
#  return "I am"
# print(abhi())
# x=y=z= "orange"
# print(x)
# print(y)
# print(z)
# fruit=["orange","apple","mango"] #unpacking
# x,y,z = fruit
# print(y)
# print(x)
# print(z)

# x = "abhi" # Global variables can be used by everyone, both inside of functions and outside.

# def myfunc():
#     print("my name " + x)
# myfunc()

def myfunc():
  global x #if we use global keyword it will create global variable inside function
  x = "fantastic"

myfunc()

print("Python is " + x)
