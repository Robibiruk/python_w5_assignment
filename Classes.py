# Vehicle class
class Vehicles:
    def move(self):
        pass
# Subclasses
class Car(Vehicles):
    def move(self):
        print("Driving🚗")

class Plane(Vehicles):
    def move(self):
        print("Flying✈️")

class Boat(Vehicles):
    def move(self):
        print("Sailing⛵")

# objects
car = Car()
airplane = Plane()
boat = Boat()

car.move()        # Output: Driving
airplane.move()   # Output: Flying
boat.move()       # Output: Sailing 