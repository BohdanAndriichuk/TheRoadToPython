def max_consistyncy(numbers:list):
    max_len=1
    temp_len=1
    for i in range(len(numbers)-1):
        if numbers[i]==numbers[i+1]:
            temp_len+=1
        else:
            temp_len=1
        if max_len<temp_len:
            max_len=temp_len
    return max_len

print(max_consistyncy([1,1,2,2,2,3]))
print(max_consistyncy([5,5,5,5]))
print(max_consistyncy([1,2,3]))
print(max_consistyncy([1,2,2,2,4,4,4,4,2,2,3]))