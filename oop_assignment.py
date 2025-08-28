# this is a class for vehicles
class Vehicle:
    def __init__(self, make, model, year):
        # these are the attributes
        self.make = make
        self.model = model
        self.year = year

    def move(self):
        # this is the move method
        print("it moves")


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors):
        super().__init__(make, model, year)
        self.num_doors = num_doors

    def move(self):
        return f"The {self.make} {self.model} is driving on the road 🚗."


class Plane(Vehicle):
    def __init__(self, make, model, year, num_engines):
        super().__init__(make, model, year)
        self.num_engines = num_engines

    def move(self):
        return f"The {self.make} {self.model} is flying through the sky ✈️."


# make some stuff
my_car = Car(make="Tesla", model="Model S", year=2023, num_doors=4)
my_plane = Plane(make="Boeing", model="747", year=2015, num_engines=4)

# put them in a list
all_vehicles = [my_car, my_plane]

# this is to see how they all move
for vehicle in all_vehicles:
    print(vehicle.move())
