a = '12345'
print(a.isdigit())
a = '$123'
print(a.isdigit())
a = 'channa1234'
print(a.isdigit())
a = 'channa'
print(a.isdigit())
a = '-5'#   '-' non-digit character so False.
print(a.isdigit())