company = {
            'names':['Amy','Ben','Chod'],
            'ids':[1,2,3],
            'depts':['HR','SALES','IT'],
            'Salaries':[91000, 72000, 45000]
        }

for i in company['depts']:
    print(i) # to get entire values of a key.
print("------------------------------>>>>>")
for i in company.get('names'):
    print(i) # to get entire values of a key.
