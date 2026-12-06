print("Example 1")

a = [1, 2, 3]
b = a
b.append(5)

print('a: ', a)
print('b: ', b)
print()

print("Example 2")

a = [1, 2, 3]
b = a[:]
b.append(5)

print('a: ', a)
print('b: ', b)
print()

print("Example 3")

a = [[1, 2], [3, 4]]
b = a[:]
b.append(5)

print('a: ', a)
print('b: ', b)
print()

print("Example 4")

a = [[1, 2], [3, 4]]
b = a[:]
a[1].append(5)

print('a: ', a)
print('b: ', b)
