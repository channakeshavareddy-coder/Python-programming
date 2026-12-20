def decorator(fun):# outer function / higher Order function
    def wrapper(brand, price):  # wrapper contains a decorator logic
        print("Gold color paper chosen")
        fun(brand, price) # function aliasing
        print("label added to the gift")
    return wrapper # outer function return wrapper.

def gift(brand, price): # this is the function to be decorated.
    print(f"{brand} is the gift price is {price}")

gift = decorator(gift)# manual decoration
gift('fastrack',15000.0) #indirectly calling wrapper function.