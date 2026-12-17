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
#adding items
#append() method
thislist.append("orange")
print(thislist)
#Insert Items
thislist.insert(4,"shitaphal")
print(thislist)
#extend list
thatlist=["abhi","shubham","ritesh","abhishek"]
thatlist.extend(thislist)
print(thatlist)
#add elements of tuple to list
thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)
#Remove Specified Item
thislist.remove("banana")
print(thislist)
#The pop() method removes the specified index.
thislist.pop(1)
print(thislist)
#The del keyword also removes the specified index:
del thislist[0]
print(thislist)
#The clear() method empties the list.
thislist.clear()
print(thislist)
#add
thislist.insert(0,"abhi")
print(thislist)
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x)
