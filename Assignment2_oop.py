
class Vehicle:
    def move(self):
        pass  


              #this inherit from clas vehicle
class Car(Vehicle):
    def move(self):
        return "Driving"

class Plane(Vehicle):
    def move(self):
        return "Flying"

class ship(Vehicle):
    def move(self):
        return "Sailing"

          # calling the fuctions here one by one 

car = Car()
plane = Plane()
ship = ship()

print(car.move())
print(plane.move())
print(ship.move())

