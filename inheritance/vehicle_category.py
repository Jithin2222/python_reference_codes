
# vehicle category using multi - level inheritance

class Vehicle:
    def category(self, name, mode):
        print(f"Category : {name}")
        print(f"Mode of transport : {mode}")


class Car(Vehicle):
    def vehicle_category(self, category, variant, color):
        print(f"Type of vehicle : {category}")
        print(f"Variant of the vehicle : {variant}")
        print(f"Color of the car : {color}")

class ElectricCar(Car):
    def car_type(self, brand, category, variant, price):
        print(f"Brand : {brand}")
        print(f"Type : {category}")
        print(f"Variant : {variant}")
        print(f"Price : {price}")

classification = ElectricCar()
classification.category('Vehicle', 'Car')
classification.vehicle_category('Car', 'Electric', 'Black')
classification.car_type('Tesla X', '2 seater', 'Electric', '60Lakh in IND' )
    









