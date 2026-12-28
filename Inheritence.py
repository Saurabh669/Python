class cars:

    @staticmethod
    def start():
        print("car started ")

    @staticmethod
    def stop():
        print("Car stopped")

class maruti(cars):
    def __init__(self,name):
        self.name=name

c1=maruti("Swift")
c1.start()


        