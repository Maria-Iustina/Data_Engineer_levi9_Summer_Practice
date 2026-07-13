cart = [ 
{'name': 'Headphones', 'price': 79.99, 'qty': 1}, 
{'name': 'USB Cable',  'price': 9.99,  'qty': 3}, 
{'name': 'Keyboard',   'price': 49.99, 'qty': 0}, 
{'name': 'Mouse',      
'price': 29.99, 'qty': 2}, 
{'name': 'USB Cable',  'price': 9.99,  'qty': 2}, 
] 

# 1. Calculate and print the total price of the cart.
total = 0
for item in cart:
    total += item['price'] * item['qty']
print(f"Pretutul tuturor produselor: {total}")
print("\n")

# 2. Apply a 10% discount to every item whose price is above 50.
for item in cart:
    if item['price'] > 50:
        item['price'] = round(0.9 * item['price'], 2)
    print(item)    

# 3. Remove all items whose quantity is 0.
print("\n")
for item in cart:
    if item['qty'] == 0:
        cart.remove(item)
print(cart) 

# 4. Sort the cart by total item value (price × quantity) descending and print it.
sorted_cart = sorted(cart, key = lambda x: item['price'] * item['price'], reverse=False)
for item in sorted_cart:
    value = item['price'] * item['qty']
    print(item['name'], "- Value: $", round(value, 2))

# 5. Find if any item appears twice by name, and merge their quantities into one entry if so.
merged_cart = []

for item in cart:
    found = False
    for merged_item in merged_cart:
        if merged_item['name'] == item['name']:
            merged_item['qty'] += item['qty']
            found = True
            break
    if not found:
        merged_cart.append(item.copy())

print("\nAdaugarea cantitatii la acelasi tip de produs daca avem mai multe intregistrari:")
for item in merged_cart:
    print(item)