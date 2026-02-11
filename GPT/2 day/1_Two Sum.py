def two_sum(numbers:list,target:int):
    for i in numbers:
        if target-i in numbers:
            return (numbers.index(i),numbers.index(target-i))
print(two_sum([2,7,11,15],9))