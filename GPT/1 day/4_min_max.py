def min_max(numbers:list):
    min_el=numbers[0]
    max_el=numbers[0]
    for el in numbers:
        if min_el>el:
            min_el=el
        if max_el<el:
            max_el=el
    return (min_el,max_el)

numbers=[3, 1, 9, 4]

print(min_max(numbers))