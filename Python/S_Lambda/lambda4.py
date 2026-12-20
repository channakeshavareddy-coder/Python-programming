#def square(n): # call back
#   return n**2
def transform(fun, col):
    nl= []
    for i in col:
        result = fun(i)
        nl.append(result)
    return nl
l = [10,20,30,40]
print(transform(lambda n : n**2,l))