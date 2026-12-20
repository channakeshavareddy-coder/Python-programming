def order(hotel, cname, *starters, drink='Water', **mains):
    print(hotel,type(hotel))
    print(cname, type(cname))
    print(starters, type(starters))
    print(drink, type(drink))
    print(mains, type(mains))
order('CKR','Channa', 'gobi','paneer','corn','fries',drink = 'Sprite', rice = 'Egg Rice', roti = 'Naan', desert = 'Gulab Jamun')
