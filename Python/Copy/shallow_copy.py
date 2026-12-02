import copy
l1 = [10, 20, 30,[40,50]]
l2 = copy.copy(l1) #Shallow copy operation.
l1.append(60)#change using l1
print(l1, id(l1))
print(l2, id(l2))# change is not reflect in l2