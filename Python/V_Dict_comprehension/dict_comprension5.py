students = {'Amy': 78, 'Ben':90, 'Chad':32}
result = {i:('Pass' if students[i]>35 else 'Fail') for i in students}
print(result)