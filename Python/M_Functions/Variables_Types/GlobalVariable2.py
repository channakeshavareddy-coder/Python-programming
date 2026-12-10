a = 100 # Global variable
b = 200
c = 300
def show():
    global a, b
    a = a + 50 # GV Modified inside the function using global keyword.
    b = b + 40
    print(f'Value a: {a}')
    print(f'Value b: {b}')
show()
c = c + 3
print(f'Value c: {c}') # GV Modified outside the function.

