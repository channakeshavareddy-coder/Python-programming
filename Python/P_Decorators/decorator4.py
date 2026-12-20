def decorator(fun):# outer function / higher Order function
    def wrapper(*args, **kwargs):  # wrapper contains a decorator logic
        print("Gold color paper chosen")
        fun(*args, **kwargs) # function aliasing
        print("label added to the gift")
    return wrapper # outer function return wrapper.

def gift(*args, **kwargs): # this is the function to be decorated.
    print(args, kwargs)

gift = decorator(gift)# manual decoration
gift('fastrack',15000.0, size = 'M') #indirectly calling wrapper function.