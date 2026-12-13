import os

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return a ** b


def sqrt(a):
    return math.sqrt(a)


def main():
    while True:
        op = input("Операция (+, -, *, /, **, sqrt) или 'q' для выхода: ")
        if op == 'q':
            break

        if op not in ('+', '-', '*', '/', '**', 'sqrt'):
            print("Ошибка: неизвестная операция. Допустимы +, -, *, /, **, sqrt")
            continue

        try:
            if op == 'sqrt':
                a = float(input("Число: "))
                if a < 0:
                    print("Ошибка: нельзя извлечь корень из отрицательного числа")
                    continue
                result = sqrt(a)
            else:
                a = float(input("Число 1: "))
                b = float(input("Число 2: "))
                result = None
                if op == '+':
                    result = add(a, b)
                elif op == '-':
                    result = subtract(a, b)
                elif op == '*':
                    result = multiply(a, b)
                elif op == '/':
                    result = divide(a, b)
                elif op == '**':
                    result = power(a, b)
            if result is not None:
                print(f"Результат: {result:.2f}")
        except ZeroDivisionError:
            print("Ошибка: деление на ноль")
        except ValueError:
            print("Ошибка: нужно ввести число")


if __name__ == "__main__":
    main()
