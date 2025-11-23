class Car():
    total_car= 0
    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        # self.total_car +=1, you can do this also
        Car.total_car +=1
    def full_name(self):
        return f"{self.__brand} {self.__model}"
    def get_brand(self):
        return self.__brand
    def fuel_type(self):
        return "petrol or diesel"
    @staticmethod
    def general_description():
        return "cars are osm, people love it!!!!!!!!!"
    @property
    # can give random name, and it would still work
    def randomname(self):
        return self.__model




class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size
    def fuel_type(self):
        return "electric charge"



yourCar = Car("BMW", "M5 series")
print(yourCar.full_name())
print(yourCar.randomname)
