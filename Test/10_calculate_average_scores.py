def calculate_average_scores(data):
    avarage_scores = 0
    new_data = {}
    for key, values in data.items():
        if len(values) > 0:
            new_data[key] = sum(values) / len(values)
        else:
            new_data[key] = None
    return new_data    


data = {
    "classA": [80, 90, 75],
    "classB": [60, 70],
    "classC": []
}

print(calculate_average_scores(data))
