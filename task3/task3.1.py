def multiply_list(elements: list[int], multiplier: int = 2) -> list[int]:
    return [item * multiplier for item in elements]


try:
    numbers = [int(x) for x in input("Введите целые числа через пробел: ").split()]
    mult_input = input("Введите множитель (Enter для 2): ")
    multiplier = int(mult_input) if mult_input else 2

    result_function = multiply_list(numbers, multiplier)
    result_lambda = list(map(lambda x: x * multiplier, numbers))

    print(f"Результат функции: {result_function}")
    print(f"Результат лямбда: {result_lambda}")
except ValueError:
    print("Ошибка: введите целые числа!")