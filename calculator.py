
print("=== КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР ===")

while True:
    try:
        num1 = float(input("\nВведите первое число: "))

        operation = input("Введите операцию (+, -, *, /, //, %, ^): ")

        num2 = float(input("Введите второе число: "))

        result = None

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

        if result is not None:
            print("Результат:", result)

    except ValueError:
        print("Ошибка: необходимо вводить числа!")

    while True:
        answer = input(
            "\nХотите выполнить ещё одну операцию? (да/нет): "
        ).lower().strip()

        if answer == "да":
            break

        elif answer == "нет":
            print("\nРабота программы завершена.")
            exit()

        else:
            print("Ошибка: введите 'да' или 'нет'.")
