import math


def addition(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Оба числа должны быть числами")
    return a + b


def substraction(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Оба числа должны быть числами")
    return a - b


def multiplication(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Оба числа должны быть числами")
    return a * b


def division(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Оба числа должны быть числами")
    if b == 0:
        raise ZeroDivisionError("Делить на ноль нельзя!")
    return a / b


def power(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Оба числа должны быть числами")
    return a ** b


def factorial(n):
    if not isinstance(n, int):
        raise TypeError("Факториал только для целых чисел")
    if n < 0:
        raise ValueError("Факториал отрицательного числа не существует")
    if n > 10:
        raise ValueError("Слишком большое число")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def square_root(n):
    if not isinstance(n, (int, float)):
        raise TypeError("Введите число")
    if n < 0:
        raise ValueError("Корень из отрицательного числа нельзя")
    return n ** 0.5


def logarithm(n):
    if not isinstance(n, (int, float)):
        raise TypeError("Введите число")
    if n <= 0:
        raise ValueError("Логарифм только для положительных чисел")
    return math.log(n)


def remainder(a, b):
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Оба числа должны быть числами")
    if b == 0:
        raise ZeroDivisionError("Делить на ноль нельзя!")
    return a % b


def get_number(text):
    while True:
        try:
            user_input = input(text)
            if user_input.lower() == 'exit':
                return None
            if '.' in user_input:
                return float(user_input)
            return int(user_input)
        except ValueError:
            print("Ошибка: введите число")


def main():
    print(" КАЛЬКУЛЯТОР ")
    print(" 9 команд, exit - выход")
    print("-" * 30)

    while True:
        print("\nдоступные действия")
        print("1. + Сложение")
        print("2. - Вычитание")
        print("3. * Умножение")
        print("4. / Деление")
        print("5. ^ Степень")
        print("6. ! Факториал")
        print("7. √ Корень")
        print("8. log Логарифм")
        print("9. % Остаток")

        choice = input("\nвыберите операцию: ").strip()

        if choice.lower() == 'exit':
            print("пока:(!")
            break

        try:
            if choice in ['1', '2', '3', '4', '5', '9']:
                a = get_number("первое число: ")
                if a is None: continue
                b = get_number("второе число: ")
                if b is None: continue

                if choice == '1':
                    result = addition(a, b)
                elif choice == '2':
                    result = substraction(a, b)
                elif choice == '3':
                    result = multiplication(a, b)
                elif choice == '4':
                    result = division(a, b)
                elif choice == '5':
                    result = power(a, b)
                else:  # choice == '9'
                    result = remainder(a, b)

                print(f"= {result}")

            elif choice == '6':
                n = get_number("Число: ")
                if n is None: continue
                if not isinstance(n, int):
                    print("Ошибка: факториал только для целых чисел")
                    continue
                result = factorial(n)
                print(f"= {result}")

            elif choice == '7':
                n = get_number("Число: ")
                if n is None: continue
                result = square_root(n)
                print(f"= {result}")

            elif choice == '8':
                n = get_number("Число: ")
                if n is None: continue
                result = logarithm(n)
                print(f"= {result}")

            else:
                print("Нет такой операции!")

        except (TypeError, ValueError, ZeroDivisionError) as error:
            print(f"Ошибка: {error}")


if __name__ == "__main__":
    main()