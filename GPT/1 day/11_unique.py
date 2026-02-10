def unique(numbers:list):
    result=[]
    for num in numbers:
        if num not in result:
            result.append(num)
    return result

a=[1, 2, 2, 3, 1]

print(unique(a))