def periodicity(numbers:list):
    result={}
    for num in numbers:
        result[num]=result.get(num,0)+1
    return result


numbers=[1, 2, 2, 3, 1]
print(periodicity(numbers))