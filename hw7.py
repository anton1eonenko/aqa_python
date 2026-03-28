# 1. filter + lambda: только нечетные
print(list(filter(lambda x: x % 2 == 1, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])))

# 2. apply_operations(numbers, *operations)
def apply_operations(numbers, *operations):
    res = list(numbers)
    for op in operations:
        res = [op(x) for x in res]
    return res

# 3. Генератор chunked(lst, size)
def chunked(lst, size):
    for i in range(0, len(lst), size):
        yield lst[i:i + size]



# 4. Генератор простых чисел + вывод первых 20
def prime_numbers():
    n = 2
    while True:
        is_prime = True
        i = 2
        while i * i <= n:
            if n % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            yield n
        n += 1

g = prime_numbers()
print([next(g) for _ in range(20)])


# 5. safe_convert(value, type_func)
def safe_convert(value, type_func):
    try:
        return type_func(value)
    except Exception:
        return None
    

# 7. Функция-калькулятор
def calculator(a, b, op):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError('Некорректные типы аргументов')
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        if b == 0:
            raise ZeroDivisionError('Деление на ноль')
        return a / b
    raise ValueError('Неизвестная операция')