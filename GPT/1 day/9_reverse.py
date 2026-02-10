def new_reverse(lst:list):
    result=[]
    len_lst=len(lst)
    for el in range(len_lst-1,-1,-1):
        result.append(lst[el])
    return result

test=[1,2,"hello",2.6]
print(new_reverse(test))