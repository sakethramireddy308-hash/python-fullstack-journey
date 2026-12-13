class Processor:
    def process(self):
        print("Processor is working")

class Computer:
    def __init__(self):
        self.obj=Processor()

    def start(self):
        self.obj.process()
        print("Computer is started")

Computer().start()