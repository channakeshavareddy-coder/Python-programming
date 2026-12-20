def decorator(fun):
    def wrapper():
        print('Function starts')
        fun()
        print('Function ends')
    return wrapper
@decorator
def login():
    print('login success')
@decorator
def signin():
    print('signin success')
@decorator
def register():
    print('register success')
login()
signin()
register()

