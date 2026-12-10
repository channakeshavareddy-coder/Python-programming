def login(user_name, password):
    print("Login Successful")
    print(f"Welcome to Home Page, {user_name}")
login('Channakeshavareddy G N', 'Channa@123')



#login('channa') TypeError: login() missing 1 required positional argument: 'password'
#login(1,2,3,4) TypeError: login() takes 2 positional arguments but 4 were given