def unique(numbers:list):
    temp_dict={}
    result=[]
    for num in numbers:
        if temp_dict.get(num,None) == None:
            result.append(num)
            temp_dict[num]=1
    return result

a=[1, 2, 2, 3, 1]

print(unique(a))