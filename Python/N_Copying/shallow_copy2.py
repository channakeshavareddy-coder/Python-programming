import copy
l1 = [10, 20, 30,[40,50]]
l2 = copy.copy(l1) #Shallow copy operation.
l1.append(60)#change using l1
print(l1)
print(l2)# change is not reflect in l2

l1[3].append(70)
print(l1)
print(l2)