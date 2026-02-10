def count_even(lst:list):
    even,not_even=0,0
    for el in lst:
        if el%2==0:
            even+=1
        else:
            not_even+=1

    return (even,not_even)

lst=[1, 2, 3, 4, 5, 6]
print(count_even(lst))