def create_discount(percent):
    return lambda price: price * (1 - percent/100)

products = {'laptop': 1000, 'mouse': 25}
cart = {'laptop': 1, 'mouse': 2}

# Discount strategies
ten_off = create_discount(10)
twenty_off = create_discount(20)

def calculate_total(cart, discount_strategy):
    total = 0
    for item, quantity in cart.items():
        discounted_price = discount_strategy(products[item])
        total += discounted_price * quantity
    return total

# Calculate totals with different discounts
original_total = sum(products[item] * qty for item, qty in cart.items())
total_10_off = calculate_total(cart, ten_off)
total_20_off = calculate_total(cart, twenty_off)

print(f"Original total: ${original_total}")
print(f"10% off total: ${total_10_off}")
print(f"20% off total: ${total_20_off}")