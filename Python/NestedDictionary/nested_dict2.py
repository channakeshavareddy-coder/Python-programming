employees = {
    'emp1':{'name':'Girish','age':24, 'dept':'SALES'},#inner dictionary
    'emp2':{'name':'Charan','age':42,'dept':'IT'},#inner dictionary
    'emp3':{'name':'Jensen','age':53,'dept':'AI'}#inner dicitionary
}
for i in employees:
    print(employees.get(i))