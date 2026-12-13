class Camera:
    def __init__(self,camera_mp,**kwargs):
        self.camera_mp=camera_mp
        super().__init__(**kwargs)

    def take_photo(self):
        print("\nTaking Photo...")
        print("Camera:",self.camera_mp)

class MusicPlayer:
    def __init__(self,brand,**kwargs):
        self.brand=brand
        super().__init__(**kwargs)

    def play_music(self):
        print("\nPlaying Music...")
        print("Music Player Brand:",self.brand)

class SmartPhone(Camera,MusicPlayer):
    def __init__(self,camera_mp,brand):
        super().__init__(
            camera_mp=camera_mp,
            brand=brand
        )

    def display(self):
        super().take_photo()
        super().play_music()
        print("\nSmartPhone is working.")

s=SmartPhone("50mp","sony")
s.display()
print(SmartPhone.mro())
