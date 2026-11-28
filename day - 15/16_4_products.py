products = [
    {"name": "хлеб", "price": 50, "qty": 3},
    {"name": "молоко", "price": 90, "qty": 2},
    {"name": "сыр", "price": 400, "qty": 1},
    {"name": "яйца", "price": 120, "qty": 2},
]
total = 0
most_expensive = 0
max_price_name = 0
names_cheap = []
for product in products:
    price = product['price'] * product['qty']
    total += price
    if product['price'] < 100:
        names_cheap.append(product['name'])
    if product['price'] > most_expensive:
        most_expensive = product['price']
        max_price_name = product['name']

print(f"Общая стоимость: {total}")
print(f"Дешевле 100: {names_cheap}")
print(f"Самый дорогой: {max_price_name}")






