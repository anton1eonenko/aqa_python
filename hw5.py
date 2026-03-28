# 1
n = int(input())
print(" | ".join(str(n * i) for i in range(1, 10)))

# 2

name = input()
age = int(input())
print(f"Через 10 лет тебе будет {age + 10} лет, {name}!")

# 3

items = ['хлеб', 'молоко', 'кофе']
prices_usd = [1.5, 2.0, 8.0]
rate = 3.2
prices_rub = list(map(lambda x: x * rate, prices_usd))
result = dict(zip(items, prices_rub))
print(result)

# 4

def fizzbuzz(n):
    return 'FizzBuzz' if n % 15 == 0 else 'Fizz' if n % 3 == 0 else 'Buzz' if n % 5 == 0 else str(n)

print(list(map(fizzbuzz, range(1, 21))))

# 5

def my_stats(*args):
    return min(args), max(args), sum(args) / len(args)

# 6

def build_profile(**kwargs):
    """Возвращает словарь с данными пользователя и ключом 'registered': True."""
    kwargs['registered'] = True
    return kwargs

# 7

def square(n):
    return n * n

def cube(n):
    return n ** 3

def is_even(n):
    return n % 2 == 0

import math_utils

if __name__ == "__main__":
    n = int(input())
    print(math_utils.square(n))
    print(math_utils.cube(n))
    print(math_utils.is_even(n))