
print("=== КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР ===")

try:
    num1 = float(input("Введите первое число: "))

    operation = input("Введите операцию (+, -, *, /, //, %, ^): ")

    num2 = float(input("Введите второе число: "))

    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            print("Ошибка: деление на ноль!")
        else:
            result = num1 / num2

    elif operation == "//":
        if num2 == 0:
            print("Ошибка: деление на ноль!")
        else:
            result = num1 // num2

    elif operation == "%":
        if num2 == 0:
            print("Ошибка: деление на ноль!")
        else:
            result = num1 % num2

    elif operation == "^":
        result = num1 ** num2

    else:
        print("Ошибка: неизвестная операция!")
        result = None

    if operation in ["+", "-", "*", "/", "//", "%", "^"]:
        if operation in ["/", "//", "%"] and num2 == 0:
            pass
        else:
            print("Результат:", result)

except ValueError:
    print("Ошибка: необходимо вводить числа!")
