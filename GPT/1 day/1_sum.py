def sum_sequence(number:int):
    result=0
    for num in range(1,number+1):
        result+=num
    return result

print(sum_sequence(5))