data = [10, 20, 30, 40, 50, 20, 30, 60, [70, 80], 90]

print("Original list:", data)


data.append([100, 110])
print("After append:", data)


data.extend([120, 130])
print("After extend:", data)


data.insert(2, 25)
print("After insert:", data)


data.remove(20)
print("After remove:", data)


last_element = data.pop()
print("Popped element:", last_element)
print("After pop:", data)


count_30 = data.count(30)
print("Count of 30:", count_30)


index_40 = data.index(40)
print("Index of 40:", index_40)


data.reverse()
print("After reverse:", data)


try:
    temp = [x for x in data if not isinstance(x, list)]
    temp.sort()
    print("Sorted top-level elements:", temp)
except Exception as e:
    print("Sorting error:", e)


flattened = []
for item in data:
    if isinstance(item, list):
        flattened.extend(item)
    else:
        flattened.append(item)

print("Flattened list:", flattened)