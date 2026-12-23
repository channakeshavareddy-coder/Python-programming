names = ['Surya', 'Chandra', 'Nakshatra']
marks = [100,50,30]
zip_o=zip(names,marks)
result = {k:('Pass' if v > 35 else 'Fail')for k,v in zip_o}
print(result)