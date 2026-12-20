def decorator(fun):
    def wrapper():
        print('Choose a cake box')
        fun()
        print('Label added to the cake')
    return wrapper

def cake():#targeted fun to decorate.
    print('Milk cake selected')

cake = decorator(cake) #manual way of decorator
cake()