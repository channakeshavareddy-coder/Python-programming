def Dog():
    print('Dog is Barking')
fun = Dog
fun()
Dog()
# Both names refer to the same object in memory
# (the function object is stored in the heap).
print(Dog)
print(fun)