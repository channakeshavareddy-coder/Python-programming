import copy
l1 = [10, 20, 30, [40,50]]
l2 = copy.deepcopy(l1)# deep copy operation.
l1.append(60)# change to outer list using l1.
print(l1,'\n------------------------>>>')
print(l2,'\n------------------------>>>')# l2 is unaffected.
l1[3].append(70)#change to inner list using l1.
print(l1, '\n------------------------>>>')
print(l2)# l2 is once again unaffected.