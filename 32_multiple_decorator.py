def authentication(func):
    def wrapper():
        print("Authentication Successful")
        func()
    return wrapper
def logger(func):
    def wrapper():
        print("Activity Recorded")
        func()
    return wrapper

@authentication
@logger
def profile():
    print("Welcome to user profile")

profile()