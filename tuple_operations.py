
t = (10, 20, 30, 40, 50, 20, 60)

print("Original tuple:", t)


count_20 = t.count(20)
print("Count of 20:", count_20)


index_40 = t.index(40)
print("Index of 40:", index_40)


temp_list = list(t)
temp_list.append(70)
t = tuple(temp_list)
print("After adding 70:", t)


slice_t = t[2:6]   # index 2 to 5
print("Sliced tuple:", slice_t)


t = t + (80, 90)
print("After concatenation:", t)


repeated = t * 2
print("Repeated tuple:", repeated)


exists = 50 in t
print("Is 50 present?", exists)


a, b, c, d, e, f, g, h, i = t   # depends on size after update
print("Unpacked values:", a, b, c, d, e, f, g, h, i)


try:
    t[0] = 100
except TypeError as e:
    print("Error:", e)


nested = (1, 2, (3, 4, 5))
print("Nested tuple:", nested)

inner_value = nested[2][1]  
print("Inner value:", inner_value)