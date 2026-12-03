dictionary = {"name":"Channakeshavareddy",
              "age":22,
              "sub":"Python"}
print("original dictionary", dictionary)
pop = dictionary.popitem()
print("Removed key & value: ", pop)
print("Current Dictionary",dictionary)
print("-------------->>>>")
print(type(pop))