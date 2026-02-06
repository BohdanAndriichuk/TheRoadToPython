def average(lst: list|None) -> float|None:
    if lst is None or len(lst) == 0:
        return None
    return sum(lst) / len(lst)

print(average([]))        # Output: None
print(average([2, 4, 6])) # Output: 4.0