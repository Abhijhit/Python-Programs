# # set()constructor to make set 
# # fruits={"apple","mango","guaua"}
# # print(type(fruits))
# # fruits.remove("mango") #also discard
# # print(fruits)
# thisset = {"apple", "banana", "cherry"}

# for x in thisset:
#   print(x)
# #union
# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}

# set3 = set1.union(set2)
# print(set3)
# #update
# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set1.update(set2)
# print(set1)
# # intersection()keeps only duplicate
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.intersection(set2)
# print(set3)
# # frozenset is an immutable version of a set.
# # Use the frozenset() constructor to create a frozenset from any iterable.
# x = frozenset({"apple", "banana", "cherry"})
# print(x)
# print(type(x))
# code challenge python
# Create the set
colors={"red", "green", "blue"}
# Print the set
print(colors)
# Add "yellow"
colors.add("yellow")
# Remove "green"
colors.discard("green")

# Print the number of items
print(len(colors))