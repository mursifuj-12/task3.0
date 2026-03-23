from typing import List, Union, Dict

def function_name(search: str, status: bool, *args, **kwargs) -> Union[List[int], str]:
    """
    обрабатывает позиционные и именованные аргументы в зависимости от параметра search.
    :param search: режим обработки аргументов.
    :param status: флаг, влияющий на обработку args:
    *True: вернуть только целые числа из args
    *False: вернуть конкатенацию всех args в строку

    args: произвольное количество позиционных аргументов любого типа
    kwargs: произвольное количество именованных аргументов

    :return:
        если search == "args" и status == True:
            список целых чисел (List[int])

        если search == "args" и status == False:
            строка, содержащая объединённые значения args (str)

        если search == "kwargs":
            строка с парами "ключ-значение" (str)

    :raises ValueError: Если передано некорректное значение search
    """
    result: List[int] = []
    result_2: str = ""

    if search == "args":
        if status:
            for i in args:
                if isinstance(i, int):
                    result.append(i)
            return result
        else:
            for i in args:
                result_2 += f"{i}"
            return result_2

    elif search == "kwargs":
        for k, v in kwargs.items():
            result_2 += "Key: {}, Value: {}; ".format(k, v)
        return result_2

    else:
        raise ValueError("Error for search")