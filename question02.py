class Car():
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def full_name(self):
        return f"{self.brand} {self.model}"

myCar = Car("toyota", "hilux")
print(myCar)
print(myCar.brand)
print(myCar.model)
print(myCar.full_name())

yourCar = Car("BMW", "M5 series")
print(yourCar)
print(yourCar.brand)
print(yourCar.model)
print(yourCar.full_name())