names = ['MrAlex', 'MsAmy', 'MrChad', 'MsRani']
nl = {i[2:]: 'Male'if i.startswith('Mr') else 'Female' for i in names}
print(nl)