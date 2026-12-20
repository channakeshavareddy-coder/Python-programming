def counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        print(count)
    return increment
fun = counter()
fun()
fun()
fun()