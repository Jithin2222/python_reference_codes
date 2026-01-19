
# vehicle rental system

class Vehicle:
    def calculate_rental_cost(self, days):
        return days * 50 
    
class Car(Vehicle):
    def calculate_rental_cost(self, days):
        return super().calculate_rental_cost(days) + 160 * days  # base cost + car additional cost * days
    

class Bike(Vehicle):
    def calculate_rental_cost(self, days):
        return super().calculate_rental_cost(days) + 30 * days
    
class LuxuryCar(Vehicle):
    def calculate_rental_cost(self, days):
        return super().calculate_rental_cost(days) + 500 * days

car = Car()
bike = Bike()
luxury_car = LuxuryCar()

print("Car rental cost for 3 days:", car.calculate_rental_cost(3))
print("Bike rental cost for 3 days:", bike.calculate_rental_cost(3))
print("Luxury Car rental cost for 3 days:", luxury_car.calculate_rental_cost(3))
