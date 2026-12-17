# list=["football","basketball","cricket","badmintion"]
# for x in range(len(list)):
#     print(list[x])
#Use the len() function to determine the length of the list, then start at 0 and loop your way through the list items by referring to their indexes.
# list=["football","basketball","cricket","badmintion"]
# x=0
# while x < len(list):
#     print(list[x])
#     x=x+1
#Looping Using List Comprehension
# list=["football","basketball","cricket","badmintion"]
# [print(x) for x in list]
# fruits=["apple","banana","mango"]
# newlist=[]
# for x in fruits:
#     if "a" in x:
#         newlist.append(x)
#         print(newlist)
# With list comprehension you can do all that with only one line of code:
# fruits=["apple","banana","mango"]
# # newlist=[x for x in fruits if "a" in x]
# newlist=[x for x in fruits if x !="apple"]
# print(newlist)
# sort in list
# fruits=["abhi","sandip","gandhale",]
# fruits.sort()
# print(fruits)
# numbers=[10,5,4,12,78,68,45]
# numbers.sort()
# print(numbers)
# # for decending
# numbers.sort(reverse=True)
# print(numbers)
# Sort the list based on how close the number is to 50:
def myfunc(n):
    return abs(n - 50)
list=[100,50,45,60]
list.sort(key=myfunc)
print(list)

# note str.lower , copy() method

# join two lists by using the + operator.  appending all the items can use the extend() method 
# List Methods
'''
append()	Adds an element at the end of the list
clear()	Removes all the elements from the list
copy()	Returns a copy of the list
count()	Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop()	Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	Sorts the list
'''