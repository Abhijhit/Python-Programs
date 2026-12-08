# 1. Create dictionary of employee
emp = {
    "id": 101,
    "name": "Abhijit",
    "salary": 25000
}

print("Employee Dictionary:", emp)

# 2. Access dictionary elements
print("Employee Name:", emp["name"])
print("Employee Salary:", emp["salary"])

# 3. Add and delete items
emp["age"] = 21
print("After adding:", emp)

del emp["age"]
print("After deleting:", emp)

# 4. Sort dictionary
sorted_emp = dict(sorted(emp.items()))
print("Sorted Dictionary:", sorted_emp)

# 5. Merge two dictionaries
emp2 = {
    "city": "Pune",
    "department": "IT"
}

emp.update(emp2)
print("Merged Dictionary:", emp)