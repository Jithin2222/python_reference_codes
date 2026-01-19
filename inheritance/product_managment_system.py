
class Product:
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price
    def display_info(self):
        print(f"ID : {self.product_id}")
        print(f"Name : {self.name}")
        print(f"Price : {self.price}")

class Electronics(Product):
    def __init__(self, product_id, name, price, brand, warranty):
        super().__init__(product_id, name, price)
        self.brand = brand
        self.warranty = warranty
    def display_electronic_info(self):
        print(f"Brand : {self.brand}")
        print(f"Warranty : {self.warranty}")

class Clothing(Product):
    def __init__(self, product_id, name, price, size, fabric):
        super().__init__(product_id, name, price)
        self.size = size
        self.fabric = fabric
    def display_clothing_info(self):
        print(f"Size : {self.size}")
        print(f"Fabric : {self.fabric}")

class Smartphone(Electronics):
    def __init__(self, product_id, name, price, brand, warranty, ram, storage):
        super().__init__(product_id, name, price, brand, warranty)
        self.ram = ram
        self.storage = storage
    
    def display_smartphone_specs(self):
        print(f"RAM: {self.ram}GB")
        print(f"Storage: {self.storage}GB")
        print("Category: Smartphone")

class SmartWatch(Electronics, Clothing):
    def __init__(self, product_id, name, price, brand, warranty, size, fabric, os, battery_life):
        # initialize Product once to avoid duplicate initialization from multiple bases
        Product.__init__(self, product_id, name, price)
        # set Electronics attributes
        self.brand = brand
        self.warranty = warranty
        # set Clothing attributes
        self.size = size
        self.fabric = fabric
        # smartwatch specific attributes
        self.os = os
        self.battery_life = battery_life

    def display_smartwatch_feature(self):
        print(f"Operating System : {self.os}")
        print(f"Battery Life : {self.battery_life} days")
        print("Category : SmartWatch (Hybrid Product)")

    def display_complete_info(self):
        print("\n"+"="*50)
        self.display_info()
        self.display_electronic_info()
        self.display_clothing_info()
        self.display_smartwatch_feature()
        print("="*50)

print("🛒 E-COMMERCE PRODUCT MANAGEMENT SYSTEM")
print("="*50)

print("\n📱 SMART PHONE PRODUCT:")
iphone = Smartphone("P001", "iPhone 15", 79999, "Apple", 12, 8, 256)
iphone.display_info()
iphone.display_electronic_info()
iphone.display_smartphone_specs()

print("\n⌚ SMART WATCH PRODUCT:")
apple_watch = SmartWatch("P002", "Apple Watch Series 9", 45999, "Apple", 12, "Medium", "Aluminum + Silicone", "watchOS", 18)
apple_watch.display_complete_info()

