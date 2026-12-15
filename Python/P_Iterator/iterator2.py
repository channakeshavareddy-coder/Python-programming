l = ['Amy', 'Ben', 'Chad']
iterator = iter(l)

for i in iterator: #Iterator object with for loop will not raise StopIterator error.
    print(i)

a = tuple(iterator)
print(a)#Returns empty tuple because for loop already exhausted the elements.
