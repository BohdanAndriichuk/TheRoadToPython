def sum_even(numbers:list):
    result=0
    for el in numbers:
        if el%2==0:
            result+=el
    return result

a=[1,2,3,4,5]

print(sum_even(a))