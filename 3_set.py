############################# JOIN
a = {1, 2, 3}
b = {3, 4, 5}

# Both of these are the same
result = a.union(b)
result = a | b

# a.update(b)
# a = a | b
# a |= b

print('union', result)

############################# INTERSECTION

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Both of these are the same
result = a.intersection(b)
result = a & b

print('intersect', result)

############################# DIFFERENCE

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Elements in a but not in b
result = a.difference(b)
result = a - b
print('difference a - b=', result)

result = b - a
print('difference b - a=', result)

############################# symmetric_difference

a = {1, 2, 3}
b = {3, 4, 5}

# Everything except what they share
result = a.symmetric_difference(b)
result = a ^ b
print('symmetric_difference', result)

# use |,- and calculate symm-diff
print('symmetric_difference manual', a-b | b-a)
print('symmetric_difference manual', (a|b) - (a&b))

############################ SUBSET SUPERSET
small = {1, 2}
big = {1, 2, 3}

print(small.issubset(big), end=" ")
print(small < big, end=" ")
print(small <= big)
# → True

print(big.issuperset(small), end=" ")
print(big > small, end=" ")
print(big >= small)
# → True

########################### DISJOINT
a = {1, 2, 3}
b = {4, 5, 6}
c = {3, 7, 8}
print('disjoint a b', a.isdisjoint(b))
# → True (no overlap)

print('disjoint a c',a.isdisjoint(c))
# → False (both have 3)

# do not use disjoint - write code that return true if completely diff otherwise false
print('manual disjoint a b', a&b == set())
print('manual disjoint a c', len(a&c) == 0 )

####################### FINALS
s = {10, 20, 30, 40}
# Membership test — O(1) speed
print(20 in s)
# → True
# Number of elements
print(len(s))
# → 4
# Shallow copy
clone = s.copy()

# frozenset is like a set but immutable
fs = frozenset([1, 2, 3, 2, 1])
# → frozenset({1, 2, 3})
