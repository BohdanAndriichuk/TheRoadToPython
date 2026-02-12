def min_subarr(numbers:list[int],target:int)->int|None:
    """Знайти довжину найменшого підмасиву, сума якого ≥ target"""
    left=0
    min_len=len(numbers)
    sum_num=0
    for right,num in enumerate(numbers):
        sum_num+=num
        while sum_num>target:
            sum_num-=numbers[left]
            left+=1
            min_len=min(min_len,right-left+1)
    return min_len
        
print(min_subarr([4,1,4,2,1],6))