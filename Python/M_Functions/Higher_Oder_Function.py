def zomato_delivery(): # Callback function.
    print('Zomato Oder is ready')

def swiggy_delivery(): # Callback function.
    print('Swiggy Order is ready')

def application(App): # Higher-Order Function
    print('Start')
    App() # it invokes the call back
    print('Stop')
# A single higher-order function can accept multiple callback.
application(zomato_delivery)
application(swiggy_delivery)
