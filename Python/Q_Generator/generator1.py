def display():
    value = 1
    yield value
    value += 2
    yield value ** 2
    value *=3
    yield value +4
    value -= 1
    yield value

gen_obj = display()
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
#print(next(gen_obj))  StopIteration.