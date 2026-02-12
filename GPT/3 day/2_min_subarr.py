def min_subarr(numbers:list[int],target:int)->int|None:
    """Знайти довжину найменшого підмасиву, сума якого ≥ target"""
    left=0
    min_len=float('inf')
    sum_num=0
    for right,num in enumerate(numbers):
        sum_num+=num
        while sum_num>=target:
            sum_num-=numbers[left]
            min_len=min(min_len,right-left+1)
            left+=1
    return min_len if min_len != float('inf') else 0
        
print(min_subarr([4,1,4,2,1],6))