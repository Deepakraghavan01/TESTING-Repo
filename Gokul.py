# Create a list
my_list = [1, 2, 3, 4, 5]

# append()
my_list.append(6)
print("After append():", my_list)

# extend()
my_list.extend([7, 8, 9])
print("After extend():", my_list)

# sort()
my_list.sort()
print("After sort():", my_list)

# count()
count = my_list.count(5)
print("Count of 5:", count)

# remove()
my_list.remove(5)
print("After remove():", my_list)

# index()
index = my_list.index(6)
print("Index of 6:", index)

# pop()
popped_element = my_list.pop()
print("Popped element:", popped_element)
print("After pop():", my_list)

# insert()
my_list.insert(0, 0)
print("After insert():", my_list)

# copy()
new_list = my_list.copy()
print("Copied list:", new_list)

# reverse()
my_list.reverse()
print("After reverse():", my_list)

# clear()
my_list.clear()
print("After clear():", my_list)
