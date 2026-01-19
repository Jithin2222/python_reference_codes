
# Ecommerce Application - Functional Programming Style


def login_user(email, username, password):
    return f"🙍‍♂️ {username} logged in with email {email} and 🔑 {password}"

def product_selection(product_name):
    return f"✅ {product_name} selected"

def add_to_cart(product_name, quantity):
    return f"➕ {quantity} of {product_name} to cart!"

def checkout(cart_items):
    return f"Checked out items: {', '.join(cart_items)}"

def delivery_details(address, contact_number, payment_method, total_amount):
    return f"Delivery address set to: {address}, Contact: {contact_number}, Payment Method: {payment_method}, Total Amount: ${total_amount}\n"

online_purchase = {
    "Login": login_user,
    "Select Product": product_selection,
    "Add to Cart": add_to_cart,
    "Checkout": checkout,
    "Delivery": delivery_details
}

def process_order(step, *args): 
    action = online_purchase.get(step)
    return action(*args) 

print("\n_____AMAZON APPLICATION_____\n")
print('='*50)

# Login 
print(process_order("Login", "jithin231@gmail.com", "gsjithin", 'mypassword123'))
print('='*50)

# Product selection
print(process_order("Select Product", "Laptop"))

# Add to cart
print(process_order("Add to Cart", "Laptop", 1))
print(process_order("Add to Cart", "Mouse", 1))
print(process_order("Add to Cart", "Keyboard", 1))
print('='*50)

# Checkout
print(process_order("Checkout", ["Laptop", "Mouse", "Keyboard"]))

# Delivery details
print(process_order("Delivery", "123 Main St", "555-1234", "Credit Card", 1500))

