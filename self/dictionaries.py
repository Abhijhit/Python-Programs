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
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x) #after the change
x = car.values()
print(x)
#EXAMPLE
car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.values()

print(x) #before the change

car["year"] = 2020

print(x) #after the change
# Get Items
x=car.items()
print(x)
if "model" in car:
    print("yes")
else:
    print("no")