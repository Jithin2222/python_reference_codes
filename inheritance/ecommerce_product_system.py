

class Product:
    store_name = "TechStore"
    store_location = "Downtown"
    tax_rate = 0.07  
    discount_rate = 0.10
    product_count = 0

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category
        Product.product_count += 1

    def calculate_final_price(self):
        tax_amount = self.price * Product.tax_rate
        discount_amount = self.price * Product.discount_rate
        final_price = self.price + tax_amount - discount_amount
        return final_price
    
    def display_info(self):
        print(f"Store : {Product.store_name}, Location: {Product.store_location}")
        print(f"Product Name: {self.name}")
        print(f"Category: {self.category}")
        print(f"Base Price: ${self.price:.2f}")
        print(f"Final Price after Tax and Discount: ${self.calculate_final_price():.2f}")

print("E-COMMERCE STORE PRODUCT DETAILS")
print('='*50)
laptop = Product("Laptop", 1200, "Electronics")
phone = Product("Smartphone", 800, "Electronics")
headphones = Product("Headphones", 150, "Accessories")

laptop.display_info()
print('-'*50)
phone.display_info()
print('-'*50)
headphones.display_info()
print('-'*50)
