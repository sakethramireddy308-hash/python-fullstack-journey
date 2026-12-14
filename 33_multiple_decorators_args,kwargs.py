def press_button(func):
    def wrapper(*args,**kwargs):
        print("Clicking Button")
        return func(*args,**kwargs)
    return wrapper

def pressed_button(func):
    def wrapper(*args,**kwargs):
        print("Clicked Button")
        return func(*args,**kwargs)
    return wrapper

@press_button
@pressed_button
def camera(name,camera_mp):
    print("Photo is completed",name,"with",camera_mp)
    return "completed"

print(camera("Saketh","50mp"))