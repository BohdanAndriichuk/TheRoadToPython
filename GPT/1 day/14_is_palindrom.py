def is_palindrom(lst:list) -> bool:
    return lst==lst[::-1]

test=[1,2,"hello",2.6]
a=[1,2,3,2,1]
b=[1,2,3]
print(is_palindrom(test))
print(is_palindrom(a))
print(is_palindrom(b))