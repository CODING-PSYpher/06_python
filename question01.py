class Car():
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

myCar = Car("toyota", "hilux")

print(myCar)
print(myCar.brand)
print(myCar.model)


yourCar = Car("BMW", "M5 series")

print(yourCar)
print(yourCar.brand)
print(yourCar.model)