# A tuple is a collection which is ordered and unchangeable,and allow duplicate values.
# Tuples are written with round brackets.
# *Tuples can also be created without the parentheses:
# To determine how many items a tuple has, use the len() function:


# thistuple = ("apple", "banana", "cherry")
# print(thistuple)
# # Check if Item Exists
# thistuple = ("apple", "banana", "cherry")
# if "apple" in thistuple:
#     print("yes, 'apple' is in the fruit tuple")

# You can convert the tuple into a list, change the list, and convert the list back into a tuple.
# x= ("apple", "banana", "cherry")
# y=list(x)
# y[1]="kiwi"
# x=tuple(y)
# print(x)
# y.append("orange")
# x=tuple(y)
# print(x)
# a=("abhi","gandhale")#tuple to tuple add
# x += a
# print(x)
# b=list(a)
# b.remove("abhi")
# a=tuple(b)
# print(a)
# del a
# print(a)
#loop in tuple
fruits= ("apple", "banana", "cherry")
for x in fruits:
    print(x)
# Loop Through the Index Numbers
for i in range(len(fruits)):
    print(fruits[i])

#using while loop
fruits=("mango","apple","banana","watermeloan")
i=0
while i<len(fruits):
    print(fruits[i])
    i=i+1

"""
Tuple Methods
Python has two built-in methods that you can use on tuples.

Method	Description
count()	Returns the number of times a specified value occurs in a tuple
index()	Searches the tuple for a specified value and returns the position of where it was found
"""