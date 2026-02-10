def buble(numbers:list):
    buble_list=[]
    for index in range(len(numbers)-1):
        buble_list.append(numbers[index+1])
    buble_list.append(numbers[0])
    return buble_list

a=[1, 2, 3, 4]
print(buble(a))