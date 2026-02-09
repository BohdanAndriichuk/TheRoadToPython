products = [
    {"name": "apple", "price": 12, "qty": 3},
    {"name": "banana", "price": 8, "qty": 5},
    {"name": "orange", "price": 15, "qty": 2}
]
def calculate_total(products):
    total=0
    for product in products:
        if product["price"] is None or product["qty"] is None:
            continue
        total+=product["price"]*product["qty"]
    return total

print(calculate_total(products))