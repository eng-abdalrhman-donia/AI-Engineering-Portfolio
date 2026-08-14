# Lists:
# Lists are mutable -> you can change the values in a list after it has been created.

test_list_1 = [1, 2, 3, 4, 5]
print(test_list_1[1])   # output: 2

test_list_1[1] = 7
print(test_list_1[1])   # output: 7

# Traversing the list:

# Way 1:

for i in test_list_1:
    print(i)

'''
output:
1
7
3
4
5

But, this only work when we want to read the list elements.
If we want to write or update, we need the indices.
'''

# Way 2:

for i in range(len(test_list_1)):
    print(f"Index: {i}, Element: {test_list_1[i]}.")

# List concatenating:
# Using + operator, we can concatenate two or more lists:

test_list_1[1] = 2 # get the original value back.
test_list_2 = [6, 7, 8, 9, 10]

test_list_3 = test_list_1 + test_list_2

for item in test_list_3:
    print(item)

# The * operator repeats the list a given number of time:

test_list_4 = test_list_3 * 2

for item in test_list_4:
    print(item)

# ####################################################################

# List slices:
# [start:end], IMPORTANT note: start is included, end is not: 1:3 -> 1, 2: start -> end-1

test_list_5 = ['a', 'b', 'c', 'd', 'e', 'f']

print(test_list_5[1:3]) # output: ['b', 'c']

# When we omit the start, like [:3] -> the start is the first element:
print(test_list_5[:3])  # output: ['a', 'b', 'c']

# When we omit the end, like [1:] -> the end is the last element:
print(test_list_5[1:])  # output: ['b', 'c', 'd', 'e', 'f']

# When we omit both start and end, the slice is a copy of the whole list:
print(test_list_5[:])   # output: ['a', 'b', 'c', 'd', 'e', 'f']

# We can write and update the list with SLICING:

test_list_5[1:3] = ['y', 'z']
print(test_list_5[:])   # output: ['a', 'y', 'z', 'd', 'e', 'f']

# #######################################################################
# List methods:

#   append(): adds a new element at the end of the list.

test_list_5.append('h')
print(test_list_5[:])   # output: ['a', 'y', 'z', 'd', 'e', 'f', 'h']

#   extend(): takes a list as an argument, and append all of the elements.

test_list_6 = ['i', 'j', 'k']
test_list_5.extend(test_list_6)
print(test_list_5[:])   # output: ['a', 'y', 'z', 'd', 'e', 'f', 'h', 'i', 'j', 'k']

#   sort(): arrange the elements of the list from low to high:
test_list_5.sort()
print(test_list_5[:])   # output: ['a', 'd', 'e', 'f', 'h', 'i', 'j', 'k', 'y', 'z']

# ###################################################################################
# Deleting elements:

# using pop() method:
test_list_5.pop(0)
print(test_list_5[:])   # output: ['d', 'e', 'f', 'h', 'i', 'j', 'k', 'y', 'z']
# NOTE: pop() method returns the deleted value:
print(test_list_5.pop(0))   #output: d
# NOTE: If you don't pass an index into the pop() method, it will delete the last element of the list.

# using del statement:
# If we don't need to store the deleted value, which pop() method stores, we can use the del statement:

del test_list_5[0]
print(test_list_5[:])   # output: ['f', 'h', 'i', 'j', 'k', 'y', 'z']

# using the remove method, which takes the element itself as an argument, not the index:
test_list_5.remove('z')
print(test_list_5[:])   # output: ['f', 'h', 'i', 'j', 'k', 'y']

