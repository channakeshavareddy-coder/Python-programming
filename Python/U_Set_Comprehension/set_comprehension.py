n = [2,3,4,5]
s = {i**2 for i in n} #Transformation logic
print(s)

s2 = {i ** 2 for i in n if i %2==0} #Filtering
print(s2)

s3 = {i**2 if i %2 == 0 else i ** 3 for i in n } # conditional transformation logic
print(s3)