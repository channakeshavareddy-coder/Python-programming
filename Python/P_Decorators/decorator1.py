def decorator(fun):# outer function / higher Order function
    def wrapper():  # wrapper contains a decorator logic
        print("Gold color paper chosen")
        fun() # function aliasing
        print("label added to the gift")
    return wrapper # outer function return wrapper.

def gift(): # this is the function to be decorated.
    print("Watch is the gift")

present = decorator(gift)# manual decoration
present() #indirectly calling wrapper function.