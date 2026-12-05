l1 = [10,20,30,[40,50]]
l2 = l1
l1.append(60)
print(l1)
print('------------------------->>>')
print(l2)
print('\nAfter updating new value in Nested Object\n')
l1[3].append(70)
print(l1)
print('------------------------->>>')
print(l2)