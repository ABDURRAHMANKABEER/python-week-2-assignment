# Creating an empty list
my_list = []

# Append elements 10, 20, 30, and 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Inserting 15 at second position
my_list.insert(1, 15)

# Extending my_list with [50, 60, 70]
my_list.extend([50, 60, 70])

# Removing the last element
my_list.pop()

#Sorting in ascending order
my_list.sort()

# index of value 30
index_30 = my_list.index(30)

# Output
print("Final list:", my_list)
print("Index of 30:", index_30)
