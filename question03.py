class Car():
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def full_name(self):
        return f"{self.brand} {self.model}"

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size

myCar = ElectricCar("Tesla", "Model Y", "69kWh")
print(myCar)
print(myCar.brand)
print(myCar.model)
print(myCar.full_name())
print(myCar.battery_size)

