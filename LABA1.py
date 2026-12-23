# 1) Сортировка пузырьком
def sort(m):
    if m is None:
        return None
    n = len(m)
    for i in range(n - 1):
        proverka = False
        for j in range(n - 1 - i):
            if m[j] > m[j + 1]:
                m[j], m[j + 1] = m[j + 1], m[j]
                proverka = True
        if not proverka:
            break
    return m

# 2) Палиндром
def palindrom(s):
    if s is None:
        return False
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# 3) Факториал
def factorial(x):
    if x < 0:
        return -1
    if x <= 1:
        return 1
    res = 1
    for i in range(2, x + 1):
        res *= i
    return res

# 4) Фибоначчи
def fibonahi(n):
    if n <= 1:
        return n
    a, b, c = 0, 1, 0
    for i in range(2, n + 1):
        c = a + b
        a = b
        b = c
    return c

# 5) Поиск подстроки
def podstroki(text, pos):
    if text is None or pos is None:
        return -1
    if len(pos) == 0:
        return 0
    if len(pos) > len(text):
        return -1
    for i in range(len(text) - len(pos) + 1):
        j = 0
        while j < len(pos) and text[i + j] == pos[j]:
            j += 1
        if j == len(pos):
            return i
    return -1

# 6) Простое число
def prost(x):
    if x <= 1:
        return False
    if x == 2:
        return True
    if x % 2 == 0:
        return False
    i = 3
    while i * i <= x:
        if x % i == 0:
            return False
        i += 2
    return True

# 7) 32-битное число в обратном порядке
def reverse(x):
    INT_MAX = 2 ** 31 - 1
    INT_MIN = -2 ** 31
    res = 0
    n = x
    while n != 0:
        temp = int(n % 10)
        if n < 0 and temp > 0:
            temp -= 10
            n = -(-n // 10)
        else:
            n = int(n / 10)
        res = res * 10 + temp
        if res > INT_MAX or res < INT_MIN:
            return 0
    return int(res)


# 8) Римское число
def rim(x):
    if x <= 0 or x > 3999:
        return ""
    hisla = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    rimh = ["M", "CM", "D", "CD", "C", "XC", "L", "XL",
            "X", "IX", "V", "IV", "I"]
    res = ""
    for i in range(len(hisla)):
        while x >= hisla[i]:
            res += rimh[i]
            x -= hisla[i]
    return res