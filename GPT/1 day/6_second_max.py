def last_max(numbers:list):
    if len(numbers)<2:
        return None
    set_num=set(numbers)
    max_set=max(set_num)
    if numbers.count(max_set)==1:
        set_num.remove(max_set)
        max_set=max(set_num)
    return max_set
    

numbers=[9,1,2,2,3]
print(last_max(numbers))