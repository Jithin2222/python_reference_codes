

class ShoppingCart:
    active_cart = 0

    def __init__(self, user):
        self.user = user
        self.items = []
        ShoppingCart.active_cart += 1
        print(f"🛒 Cart created for {user}. Active carts : {ShoppingCart.active_cart}")

    def add_item(self, item, price):
        self.items.append({"item": item, "price": price})
        print(f"📥 {item} added for ${price}")

    def checkout(self):
        total = sum(item['price'] for item in self.items)
        print(f"📋 Checkout complete! Total : ${total}")
        return total

    def __del__(self):
        ShoppingCart.active_cart -= 1
        print(f"🗑️ Cart for {self.user} destroyed. Active carts: {ShoppingCart.active_cart}")

print("\n----🧾 SHOPPING CART----")
print('='*50)

# Create Cart
cart1 = ShoppingCart('Jithin')

# Using the cart
cart1.add_item("Samsung s25", 90000)
cart1.add_item("Omen Laptop", 119000)
cart1.add_item("Nothing earbuds", 4000)
cart1.checkout()

'''
CREATE: Manufactured in factory (__init__)

USAGE: You drink water from it (add_item, checkout)

DELETE: Recycled when empty (__del__)
'''