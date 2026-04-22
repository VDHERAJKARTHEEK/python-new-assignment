
s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}

print("Original s1:", s1)


s1.add(60)
print("After add(60):", s1)

s1.update([70, 80, 90])
print("After update([70,80,90]):", s1)

s1.remove(20)
print("After remove(20):", s1)



s1.discard(100)
print("After discard(100):", s1)



removed_element = s1.pop()
print("Popped element:", removed_element)
print("After pop():", s1)



s_copy = s1.copy()
s_copy.add(999)
print("Original set:", s1)
print("Modified copy:", s_copy)



temp_set = s1.copy()
temp_set.clear()
print("After clear():", temp_set)
print("Length after clear:", len(temp_set))


dup_list = [1, 2, 2, 3, 3, 4]
unique_set = set(dup_list)
print("Set (duplicates removed):", unique_set)



sorted_list = list(unique_set)
sorted_list.sort()
print("Sorted list:", sorted_list)