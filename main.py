class Cars:
    def __init__(self, color, seats):
        self._wheels = "4"
        self.color = color
        self.seats = seats
    def sentence(self):
        print("the color of the car will be {}, the car will have {} wheels, and the amount of seats will be {}".format(self.color, self._wheels, self.seats))

class Brand(Cars):
    def __init__(self, brand, type, color, seats):
        self.brand = brand
        self.type = type
        super().__init__(color, seats)
    def show(self):
        print("the car brand will be {}, it will be a {} {} with {} seats".format(self.brand, self.color, self.type, self.seats))

obj1 = Cars("red", "6")
obj1.sentence()

obj2 = Brand("porsche", "convertable", "navy", "2")
obj2.show()

