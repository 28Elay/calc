while True:
    op = input("Операция (+, -, *, /, **) или 'q' для выхода: ")
    if op == 'q': break
    
    if op not in ('+', '-', '*', '/', '**'):
        print("Ошибка: неизвестная операция. Допустимы +, -, *, /, **")
        continue
    
    try:
        a = float(input("Число 1: "))
        b = float(input("Число 2: "))
        result = None
        if op == '+': result = a + b
        elif op == '-': result = a - b
        elif op == '*': result = a * b
        elif op == '/': result = a / b
        elif op == '**': result = a ** b
        if result is not None:
            print(f"Результат: {result:.2f}")
    except ZeroDivisionError:
        print("Ошибка: деление на ноль")
    except ValueError:
        print("Ошибка: нужно ввести число")