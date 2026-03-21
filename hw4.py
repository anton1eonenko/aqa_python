1
a = int(input('введи'))
if a > 0: 
    a += 1

print(a)

2

a = { 1, 3, 5 }

def number_of_positive_int(set): 
    result = []
    for i in set: 
        if i > 0: 
            result.append(i)
    return len(result)


print(number_of_positive_int(a))


4

a = int(input('введи число a'))
b = int(input('введи число b'))

def sum(first: int, last: int): 
    result: int = 0
    for i in range(first, last + 1): 
        result += i
    return result


print(sum(a, b))

5

data = a = list(map(int, input().split()))

def func(data): 
    mult_pos_result: int = 1
    sum_neg = []
    sum_neg_result: int = 0

    for i in data: 
        if i > 0: 
            mult_pos_result *= i
        else: 
            sum_neg.append(i)

    for a in sum_neg: 
        sum_neg_result += a

    return f'произведение положительных {mult_pos_result}, количество отрицательных {len(sum_neg)}, сумма отрицательных - {sum_neg_result}'


print(func(data))

6

n = int(input('введи число N'))

def mult(n: int): 
    result: int = 1
    for i in range(1, n + 1): 
        result *= i
    return result


print(mult(n))

8

def happy_number(n: int) -> bool:
    seen = set() 

    while n != 1:
        if n in seen: 
            return False
        seen.add(n)

        n = sum(int(digit) ** 2 for digit in str(n))
    return seen


print(happy_number('19'))
