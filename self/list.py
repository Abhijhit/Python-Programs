mylist = ["apple", "banana", "cherry"]
print(mylist)
# Lists are used to store multiple items in a single variable.
# Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage
#List items are ordered, changeable, and allow duplicate values.
print(len(mylist))
#List items can be of any data type:
print(type(mylist))
# It is also possible to use the list() constructor when creating a new list.
thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist)
#accesing
thislist = ["apple", "banana", "cherry"]
print(thislist[1])
if "apple" in thislist: #to check item listed
    print("yes,'apple' is in the fruits list")
#to change the iteam
thislist[1]="watermeloan"
print(thislist)
thislist[1:2]=["pear","guaua"]
print(thislist)
thislist.insert(4,"mango")
print(thislist)
