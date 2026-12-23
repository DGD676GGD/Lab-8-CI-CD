
import pytest
from LABA1 import (sort, palindrom, factorial, fibonahi,podstroki, prost, reverse, rim)

# 1) Сортировка
class TestSort:

    # Тест 1: обычный массив
    def test_sort1(self):
        input_ = [34, 2, 1004, 67, 68, -9]
        res = sort(input_)
        assert res == [-9, 2, 34, 67, 68, 1004]

    # Тест 2: уже отсортированный
    def test_sort2(self):
        input_ = [2, 4, 67, 100, 103]
        res = sort(input_)
        assert res == [2, 4, 67, 100, 103]

    # Тест 3: None
    def test_sort3(self):
        input_ = None
        res = sort(input_)
        assert res is None

    # Тест 4: пустой массив
    def test_sort4(self):
        input_ = []
        res = sort(input_)
        assert res == []

# 2) Палиндром
class TestPalindrom:

    # Тест 1: обычный палиндром
    def test_palindrom1(self):
        res = palindrom("шалаш")
        assert res is True

    # Тест 2: не палиндром
    def test_palindrom2(self):
        res = palindrom("данечек")
        assert res is False

    # Тест 3: один символ
    def test_palindrom3(self):
        res = palindrom("П")
        assert res is True

    # Тест 4: пустая строка
    def test_palindrom4(self):
        res = palindrom("")
        assert res is True

# 3) Факториал
class TestFactorial:

    # Тест 1: обычное значение
    def test_factorial1(self):
        res = factorial(10)
        assert res == 3_628_800

    # Тест 2: 0! = 1
    def test_factorial2(self):
        res = factorial(0)
        assert res == 1

    # Тест 3: -2! = -1
    def test_factorial3(self):
        res = factorial(-2)
        assert res == -1

    # Тест 4: большое число
    def test_factorial4(self):
        res = factorial(20)
        assert res == 2_432_902_008_176_640_000

# 4) Фибоначчи
class TestFibonahi:

    # Тест 1: обычное значение
    def test_fibonahi1(self):
        res = fibonahi(10)
        assert res == 55

    # Тест 2: F(1) = 1
    def test_fibonahi2(self):
        res = fibonahi(1)
        assert res == 1

    # Тест 3: F(0) = 0
    def test_fibonahi3(self):
        res = fibonahi(0)
        assert res == 0

    # Тест 4: большое число
    def test_fibonahi4(self):
        res = fibonahi(67)
        assert res == 44_945_570_212_853

# 5) Поиск подстроки
class TestPodstroki:

    # Тест 1: найдено
    def test_podstroki1(self):
        res = podstroki("с в а г а свага", " свага")
        assert res == 9

    # Тест 2: None, None
    def test_podstroki2(self):
        res = podstroki(None, None)
        assert res == -1

    # Тест 3: не найдено
    def test_podstroki3(self):
        res = podstroki("w W w W w", "абвгд")
        assert res == -1

    # Тест 4: пустая позиция
    def test_podstroki4(self):
        res = podstroki("abcde", "")
        assert res == 0

    # Тест 5: позиция длиннее текста
    def test_podstroki5(self):
        res = podstroki("aбв", "абвгд")
        assert res == -1

# 6) Простое число
class TestProst:

    # Тест 1: обычное простое число
    def test_prost1(self):
        res = prost(11)
        assert res is True

    # Тест 2: не простое
    def test_prost2(self):
        res = prost(52)
        assert res is False

    # Тест 3: 2
    def test_prost3(self):
        res = prost(2)
        assert res is True

    # Тест 4: 1 — не простое
    def test_prost4(self):
        res = prost(1)
        assert res is False

    # Тест 5: отрицательное
    def test_prost5(self):
        res = prost(-30)
        assert res is False

# 7) 32-битное число в обратном порядке
class TestReverse:

    # Тест 1: положительное
    def test_reverse1(self):
        res = reverse(123)
        assert res == 321

    # Тест 2: отрицательное и ноль на конце
    def test_reverse2(self):
        res = reverse(-120)
        assert res == -21

    # Тест 3: ноль
    def test_reverse3(self):
        res = reverse(0)
        assert res == 0

    # Тест 4: переполнение
    def test_reverse4(self):
        res = reverse(1534236469)
        assert res == 0

# 8) Римское число
class TestRim:

    # Тест 1: обычное число
    def test_rim1(self):
        res = rim(58)
        assert res == "LVIII"

    # Тест 2: большое число
    def test_rim2(self):
        res = rim(3876)
        assert res == "MMMDCCCLXXVI"

    # Тест 3: 0
    def test_rim3(self):
        res = rim(0)
        assert res == ""

    # Тест 4: слишком большое число
    def test_rim4(self):
        res = rim(5052)
        assert res == ""

