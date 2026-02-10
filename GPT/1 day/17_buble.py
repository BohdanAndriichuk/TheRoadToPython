def buble(numbers:list):
    temp=numbers[0]
    len_nums=len(numbers)
    for index in range(len_nums-1):
        numbers[index]=numbers[index+1]
    numbers[len_nums-1]=temp
    return numbers

a=[1, 2, 3, 4]
print(buble(a))