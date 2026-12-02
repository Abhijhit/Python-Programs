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
fruits=["apple","banana","mango"]
# newlist=[x for x in fruits if "a" in x]
newlist=[x for x in fruits if x !="apple"]
print(newlist)
