def count_occurrences(numbers):
    dict_numbers = dict.fromkeys(set(numbers), 0)

    for num in numbers:
        dict_numbers[num] += 1

    return dict_numbers

numbers = [1, 2, 2, 3, 3, 3, 4]

print(count_occurrences(numbers))  # Output: {1: 1, 2: 2, 3: 3, 4: 1} 