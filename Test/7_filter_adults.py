def filter_adults(users):
    return [user["name"] for user in users if user["age"] >= 18]

users = [
    {"name": "Anna", "age": 17},
    {"name": "Oleg", "age": 22},
    {"name": "Ivan", "age": 16},
    {"name": "Maria", "age": 30}
]

print(filter_adults(users))