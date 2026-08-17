a = {1, 2, 3}
b = {3, 4, 5}
result = a-b | b - a
print(result)

a = {1, 2, 3}
b = {4, 5, 6}
c = {3, 7, 8}
print(a&b == set())
print(a&c == set())
