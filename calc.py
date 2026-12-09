while True:
    op = input("Операция (+, -, *, /, **) или 'q' для выхода: ")
    if op == 'q': break
    
    if op not in ('+', '-', '*', '/', '**'):
        print("Ошибка: неизвестная операция. Допустимы +, -, *, /, **")
        continue
    
    try:
        a = float(input("Число 1: "))
        b = float(input("Число 2: "))
        if op == '+': print(a + b)
        elif op == '-': print(a - b)
        elif op == '*': print(a * b)
        elif op == '/': print(a / b)
        elif op == '**': print(a ** b)
    except ZeroDivisionError:
        print("Ошибка: деление на ноль")
    except ValueError:
        print("Ошибка: нужно ввести число")