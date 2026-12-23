mains = ['Dosa','Puri','Noodles','Parotha','Upma']
sides = ['Chutney','Sambar', 'Sauce']
cost = [60,40,80,90,75]
zip_obj = zip(mains,sides,cost)
print(next(zip_obj))
print(next(zip_obj))
print(next(zip_obj))
#print(next(zip_obj)),Note: it stops at shortest iterable and used for pairing and mapping.