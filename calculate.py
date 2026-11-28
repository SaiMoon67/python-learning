def calculate(num1, num2, operation):
    if operation == "*":
        return num1 * num2
    elif operation == "+":
        return num1 + num2
    elif operation == "-":
        return num1 - num2
    elif operation == "/":
        return num1 / num2
    elif operation == "**":
        return num1 ** num2
    elif operation == "//":
        return num1 // num2
    elif operation == "%":
        return num1 % num2

valid_operations = ("*", "+", "-", "/", "**", "//", "%")
valid_answers = ("да", "д", "y", "yes", "1")

while True:
    operation = input("Выберите операцию (*, +, -, /, %, **, //) или 'q' для выхода: ").strip()
    if operation.lower() == "q":
        print("До свидания!")
        break

    if operation not in valid_operations:
        print("Такой операции не существует")
        continue

    try:
        n1 = float(input("Введите первое число: "))
        n2 = float(input("Введите второе число: "))

        result = calculate(n1, n2, operation)
        print(f"Результат: {result}")

        while True:
            answer = input("Хотите выйти из программы? (да - выйти, нет - продолжить): ").strip().lower()
            if answer in valid_answers:
                print("До свидания!")
                break
            if answer in ("нет", "н", "n", "no", "0"):
                break  
            print("Не поняла ответ. Введите 'да' или 'нет' (или 1 / 0).")

        if answer in valid_answers:
            break

    except ValueError:
        print("Введите корректное число!")
    except ZeroDivisionError:
        print("Ошибка. Деление на 0 запрещено!")
