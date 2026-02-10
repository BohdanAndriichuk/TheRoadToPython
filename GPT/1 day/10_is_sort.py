def is_sort(numbers:list):
    for index in range(len(numbers)-1):
        if numbers[index]>numbers[index+1]:
            return False #не зростаючий список
    return True
a=[1, 2, 3, 4] 
b=[1, 3, 2]

print(is_sort(a))
print(is_sort(b))

