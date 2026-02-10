def fizz_buzz(number:int):
    result=""
    if number%3==0:
        result="Fizz"
    if number%5==0:
        result+="Buzz"
        return result #це відповідь для числа що ділиться на 5 і на 15
    if result=="": #перевірка чи ділилось на 3 і 5
        result=str(number)
    return result

numbers=[7,3,15,22,30,44,0,10]
for num in numbers:
    print(fizz_buzz(num))