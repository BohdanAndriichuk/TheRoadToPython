def devine_min_max(numbers:list):
    sort_num=sorted(numbers)
    return sort_num[-1]-sort_num[0]

a=[1,2,3,9]

print(devine_min_max(a))