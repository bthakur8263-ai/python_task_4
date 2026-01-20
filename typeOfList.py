# 1. append() - Adds a single element to the end of the list.


l1 = []

l1.append([x**2 for x in range(5)]) 
print('l1=', l1)
print('_'*20)

l1.append({'id': 1, 'data': [10, 20]}) 
print('l1=', l1)
print('_'*20)

l1.append(l1[:]) 
print('l1=', l1)
print('_'*20) 

l1.append(list(range(1, 50, 5))[::2]) 
print('l1=', l1)
print('_'*20)

l1[0].append('new_inner')
print('l1=', l1)
print('_'*20) 

l1.append(bytes([65, 66]))
print('l1=', l1)
print('_'*20) 

l1.append(lambda x: x + 1) 
print('l1=', l1)
print('_'*20)

l1.append([i for i in "python" if i in "aeiou"])
print('l1=', l1)
print('_'*20)

l1.append(complex(2, 3)) 
print('l1=', l1)
print('_'*20)

l1.append(None if not l1 else "Not Empty")
print('l1=', l1)
print('_'*20)

# 2. extend() - Extends the list by appending elements from an iterable.

l2 = []

l2.extend(range(100, 110)) 
print('l2=', l2)
print('_'*20)

l2.extend([i for i in range(10) if i % 2 == 0])
print('l2=', l2)
print('_'*20)

l2.extend(zip(['a', 'b'], [1, 2])) 
print('l2=', l2)
print('_'*20)

l2.extend("Complex") 
print('l2=', l2)
print('_'*20)

l2.extend(map(str, [1, 2, 3])) 
print('l2=', l2)
print('_'*20)

l2.extend(l2[0:5]) 
print('l2=', l2)
print('_'*20)

l2.extend(reversed([9, 8, 7])) 
print('l2=', l2)
print('_'*20)

l2.extend(set([1, 1, 2, 2])) 
print('l2=', l2)
print('_'*20)

l2.extend([x for x in range(50) if x % 7 == 0]) 
print('l2=', l2)
print('_'*20)

l2.extend(iter([10, 20])) 
print('l2=', l2)
print('_'*20)

# 3. insert() - Inserts an element at a specified position.

l3 = [10, 20]

l3.insert(len(l3)//2, "middle") 
print('l3=', l3)
print('_'*20)

l3.insert(0, [j for j in range(3)]) 
print('l3=', l3)
print('_'*20)

l3.insert(-1, "penultimate") 
print('l3=', l3)
print('_'*20)

l3.insert(1, l3.pop(0)) 
print('l3=',l3)
print('_'*20)

l3.insert(100, "end") 
print('l3=', l3)
print('_'*20)

l3.insert(0, (1, 2, 3)) 
print('l3=', l3)
print('_'*20)

l3.insert(1, "deep") 
print('l3=', l3)
print('_'*20)

l3.insert(1, list(filter(None, [0, 1, False, 2]))) 
print('l3=', l3)
print('_'*20)

l3.insert(0, l3.count('a'))
print('l3=', l3)
print('_'*20)

l3.insert(2, "python" * 3)
print('l3=', l3)
print('_'*20)

# 4. sort() - Sorts the list in ascending order by default.

l4 = [3, 'apple', [1, 2], 2.5, 'banana', [0], 1, 'cherry', [3, 4, 5], 0]

l4.sort(key=lambda x: str(x)) 
print('l4=', l4)
print('_'*20)

l4.sort(key=str, reverse=True)
print('l4=', l4)
print('_'*20)

l4.sort(key=lambda x: (0, x) if isinstance(x, int) else (1, str(x)))
print('l4=', l4)
print('_'*20)

l4.sort(key=str,reverse=False) 
print('l4=', l4)
print('_'*20)

l4.sort(key=lambda x: sum(x) if isinstance(x, list) and all(isinstance(i, int) for i in x) else 0)
print('l4=', l4)
print('_'*20)

l4.sort(key=lambda x: str(x)[-1]) 
print('l4=', l4)
print('_'*20)

l4.sort(key=lambda x: abs(x) if isinstance(x, (int, float)) else 0)
print('l4=', l4)
print('_'*20)

l4.sort(key=lambda x: str(x[0]) if isinstance(x, list) else str(x))
print('l4=', l4)
print('_'*20)

l4.sort(key=lambda x: str(x).lower())
print('l4=', l4)
print('_'*20)

l4.sort(key=lambda x: 0 if x == 'a' else 1)
print('l4=', l4)
print('_'*20)

# 5. pop() - Removes and returns an element at a specified position.

l5 = [100, 'data', [1, 2, 3], 3.14, 'info', [4, 5], 42,'a','b','c','x','y','z']

val = l5.pop(1)[0]
print(f'Popped value: {val}')
print(f'List after pop: {l5}')
print('_'*20)

l5.insert(0, l5.pop())
print(f'List after inserting popped value from l1: {l5}')
print('_'*20)

l5.pop(len(l5) // 2)
print(f'List after popping middle element: {l5}')
print('_'*20)

l5.pop(-2)
print(f'List after popping second last element: {l5}')
print('_'*20)

[l5.pop() for _ in range(3)]
print(f'List after popping last three elements: {l5}')
print('_'*20)

l5.pop(0) if l5[0] == 'a' else None
print(f'List after conditional pop: {l5}')
print('_'*20)

l5.pop(l5.index('a'))
print(f'List after popping element "b": {l5}')
print('_'*20)

l5.pop()
print(f'List l5 after popping from its first element: {l5}')
print('_'*20)

l5 = list(range(10)); l5.pop(sum([1,2]))
print(f'List after popping index 3: {l5}')
print('_'*20)

item = l5.pop() if l5 else None
print(f'Popped item from l5: {item}')
print(f'List after pop: {l5}')
print('_'*20)

# 6. remove() - Removes the first occurrence of a specified value.

l6 = [1, 2, 3, 4,5, 'data', 2.5, 'info', 3, [1, 2], 'data', 4.5, [3, 4],['a','b'],'c','a','x','y','z']

l6.remove(['a', 'b'])
print('l6=', l6)
print('_'*20)

l6.remove('info')
print('l6=', l6)
print('_'*20)

l6.remove(next(x for x in l6 if isinstance(x, list)))
print('l6=', l6)
print('_'*20)

l6.remove(5.0)
print('l6=', l6)
print('_'*20)

while 'a' in l6: l6.remove('a')
print('l6=', l6)
print('_'*20)   

l6.remove('c')
print('l6=', l6)
print('_'*20)

l6.remove('data')
print('l6=', l6)
print('_'*20)

l6.remove([3, 4])
print('l6=', l6)
print('_'*20)

if 'z' in l6: l6.remove('z')
print('l6=', l6)
print('_'*20)

# 7. index() - Returns the index of the first occurrence of a specified value.

l7 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', [1, 2], [3, 4], list(range(1, 10)), True, False]

l7.index('a', 2)
print('Index of [a, 2]:', l7.index('a', 2))
print('_'*20)

l7.index(1, 2) 
print('Index of "a" starting from index 2:', l7.index(1, 2))
print('_'*20)

l7.index(10,  5)
print('Index of 10 between indices 0 and 5:', l7.index(10, 5))
print('_'*20)

l7.index(list(range(1, 10))) 
print('Index of list(range(1, 10)):', l7.index(list(range(1, 10))))
print('_'*20)

l7.index(2) 
print('Index of 2 in l7[1]:', l7.index(2))
print('_'*20)

l7.index(True) 
print('Index of True:', l7.index(True))
print('_'*20)

[l7.index(x) for x in l7 if isinstance(x, int)] 
print('Indices of integers in l7:', [l7.index(x) for x in l7 if isinstance(x, int)])
print('_'*20)

len(l7) - 1 - l7[::-1].index('a')
print('Last index of "a":', len(l7) - 1 - l7[::-1].index('a'))
print('_'*20)  

l7.index(False)
print('Index of False:', l7.index(False))
print('_'*20)

l7.index(l7[0])
print('Index of first element:', l7.index(l7[0]))
print('_'*20)

# 8. count() - Returns the number of occurrences of a specified value.

l8 = [1, 2, 2, 3, 3, 3, 'a', 'b', 'b', 'c', 'c', 'c', [1], [1], [2], [2], [2], True, False, True, None, None, None]

print(l8.count([1]))
print('_'*20)

print(l8.count(10 > 5))
print('_'*20)

print(l8.count([]))
print('_'*20)

print(l8.count(range(1, 5)))
print('_'*20)

print(l8.count('a') / len(l8))
print('_'*20)

print(sum(sub.count(True) for sub in l8 if isinstance(sub, list)))
print('_'*20)

if l8.count(False) > 1: print("Duplicate User")
else: print("Unique User")
print('_'*20)

print(l8.count(1) + l8.count('a'))
print('_'*20)

print(l8.count([1]))
print('_'*20)

print(l8.count(None))
print('_'*20)