a = 100 # Global variable
def show():
    print('Accessing GV inside function.', a) #GV can be accessed inside function.
show()
print('Accessing GV outside function.', a) # GV can be accessed outside function.