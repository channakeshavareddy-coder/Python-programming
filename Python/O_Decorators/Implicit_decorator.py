def decorator(fun):# outer function / higher Order function
    def wrapper(*args, **kwargs):  # wrapper contains a decorator logic
        print("Gold color paper chosen")
        fun(*args, **kwargs) # function aliasing
        print("label added to the gift")
    return wrapper # outer function return wrapper.
@decorator
def gift(*args, **kwargs): # this is the function to be decorated.
    print(args, kwargs)

#= decorator(gift)# manual decoration not required when python implicitly do decoration using @ symbol and decorator function name.
gift('fastrack',15000.0, size = 'M') #indirectly calling wrapper function.
