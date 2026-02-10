def new_index(numbers:list,num):
    result=-1
    for index in range(len(numbers)):
        if numbers[index]==num:
            result=index
            break
    return result

a=[1,2,3,4,5,6,1,2,3,4,5]

print(new_index(a,7))
