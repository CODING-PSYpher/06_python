class Car():
    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
    def get_brand(self):
        return self.__brand
    def full_name(self):
        return f"{self.__brand} {self.model}"


myCar = Car("Tesla", "Model Y")
print(myCar)
print(myCar.get_brand())
print(myCar.model)
print(myCar.full_name())
