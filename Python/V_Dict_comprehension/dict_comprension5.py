students = {'Amy': 78, 'Ben':90, 'Chad':32}
result = {k:('Pass' if v > 35 else 'Fail') for k,v in students.items()}
print(result)