class Brand:
    def __init__(self,name):
        self.name=name

class Car(Brand):
    def info(self):
        print(f"{self.name} is a brand of car")

class Chips(Brand):
    def info(self):
        print(f"{self.name} is a brand of chips.")

car1=Car("Toyota")
car2=Car("Mercedes")
chips1=Chips("Lays")
chips2=Chips("Doritos")

car1.info()
car2.info()
chips1.info()
chips2.info()