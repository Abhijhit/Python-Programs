# """
# Dictionaries are used to store data values in key:value pairs.
# A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
# """
# dic={
#     "brand":"ford",
#     "model":"mustang",
#     "year":1964
# }
# print(dic)
# print(dic["brand"]) #You can access the items of a dictionary by referring to its key name, inside square brackets:
# # There is also a method called get() that will give you the same result:
# x = dic.get("model")
# #constructor
# thisdict=dict(name="abhi",age=18,country="india")
# print(thisdict)
# # get keys()
# x=thisdict.keys()
# print(x)
# Example
# car = {
# "brand": "Ford",
# "model": "Mustang",
# "year": 1964
# }

# x = car.keys()

# print(x) #before the change

# car["color"] = "white"

# print(x) #after the change
# x = car.values()
# print(x)
# #EXAMPLE
# car = {
# "brand": "Ford",
# "model": "Mustang",
# "year": 1964
# }

# x = car.values()

# print(x) #before the change

# car["year"] = 2020

# print(x) #after the change
# # Get Items
# x=car.items()
# print(x)
# if "model" in car:
#     print("yes")
# else:
#     print("no")


""" 
 for x in thisdict.values():
  print(x) 
  for x in thisdict.keys():
  print(x)

  Loop through both keys and values, by using the items() method:

  for x, y in thisdict.items():
  print(x, y)
"""
# Python - Nested Dictionaries
# A dictionary can contain dictionaries, this is called nested dictionaries.
# myfamily = {
#   "child1" : {
#     "name" : "Emil",
#     "year" : 2004
#   },
#   "child2" : {
#     "name" : "Tobias",
#     "year" : 2007
#   },
#   "child3" : {
#     "name" : "Linus",
#     "year" : 2011
#   }
# }
# print(myfamily)
# # Create three dictionaries, then create one dictionary that will contain the other three dictionaries:
# child1 = {
#   "name" : "Emil",
#   "year" : 2004
# }
# child2 = {
#   "name" : "Tobias",
#   "year" : 2007
# }
# child3 = {
#   "name" : "Linus",
#   "year" : 2011
# }

# myfamily = {
#   "child1" : child1,
#   "child2" : child2,
#   "child3" : child3
# }
# print(myfamily)
# # Access Items in Nested Dictionaries
# print(myfamily["child2"]["name"])
# # Loop Through Nested Dictionaries

# myfamily = {
#   "child1" : {
#     "name" : "Emil",
#     "year" : 2004
#   },
#   "child2" : {
#     "name" : "Tobias",
#     "year" : 2007
#   },
#   "child3" : {
#     "name" : "Linus",
#     "year" : 2011
#   }
# }

# for x, values in myfamily.items():
#     print(x)
    
#     for y in values:
#         print(y + ':', values[y])

# Challenge: Dictionaries Basics
# Create the dictionary
car={
      "brand":"Ford",
      "model":"Mustang",
      "year":2024
    }
# Print the model
print(car["model"])
# Add a color key
car["color"]="red"
# Remove the brand key
car.pop("brand")
# Print the dictionary
print(car)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]