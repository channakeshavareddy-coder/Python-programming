def outer():
    e_name = 'Channa Keshava Reddy G N'
    salary = 50000.0
    age = 22
    def inner():
        print('Name: ', e_name)# can be accessed without nonlocal.
        nonlocal salary
        salary += 3500.0
        print('Salary: ', salary)
        #age += 1 --UnboundLocalError because modified without nonlocal.
    inner()
outer()