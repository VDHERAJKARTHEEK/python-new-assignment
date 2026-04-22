# Given dictionary
student = {
    "name": "John",
    "age": 21,
    "marks": {"math": 80, "science": 90}
}

# 1. Access name using get()
name = student.get("name")
print("Name:", name)

# 2. Add new key grade using assignment
student["grade"] = "A"
print("After adding grade:", student)

# 3. Update age using update()
student.update({"age": 22})
print("After updating age:", student)

# 4. Remove age using pop()
removed_age = student.pop("age")
print("Removed age:", removed_age)
print("After removing age:", student)

# 5. Remove last inserted item using popitem()
last_item = student.popitem()
print("Removed last item:", last_item)
print("After popitem:", student)

# 6. Get all keys using keys()
keys = student.keys()
print("Keys:", keys)

# 7. Get all values using values()
values = student.values()
print("Values:", values)

# 8. Get all items using items()
items = student.items()
print("Items:", items)

# 9. Use setdefault() to add city
student.setdefault("city", "Hyderabad")
print("After setdefault:", student)

# 10. Merge another dictionary using update()
extra_data = {"course": "Python", "year": 2025}
student.update(extra_data)
print("After merging dictionary:", student)