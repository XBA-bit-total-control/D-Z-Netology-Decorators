from datetime import datetime
from functools import wraps
import types
import os


#                       Задание первое
def logger(func):
    """
    Декоратор для логирования
    """

    @wraps(func)
    def logging_function(*args, **kwargs):
        with open('main.log', 'a', encoding="utf-8") as file:
            result = func(*args, **kwargs)
            file.write(
                f"""
Функция '{func.__name__}' вызвана {datetime.now()}
    {f"""Аргументы при вызове:
        - Позиционные {f"{args}" if args else "отсутствуют"}
        - Именованные {f"{kwargs}" if kwargs else "отсутствуют"}""" if args or kwargs else "Аргументы не передавались"}
    {f"Вернула функция {result}" if result is not None else "Возврат пустой -> None"}
                """
            )
            return result

    return logging_function


def test_1():
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'

    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path, "r+t", encoding="utf-8") as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_1()


#                       Задание второе
def logger(path):
    """
    Декоратор для логирования по переданному
    в аргумент пути
    """

    def __logger(func):

        @wraps(func)
        def logging_function(*args, **kwargs):
            with open(path, 'a', encoding="utf-8") as file:
                result = func(*args, **kwargs)
                file.write(
                    f"""
Функция '{func.__name__}' вызвана {datetime.now()}
    {f"""Аргументы при вызове:
        - Позиционные {f"{args}" if args else "отсутствуют"}
        - Именованные {f"{kwargs}" if kwargs else "отсутствуют"}""" if args or kwargs else "Аргументы не передавались"}
    {f"Вернула функция {result}" if result is not None else "Возврат пустой -> None"}
                    """
                )
                return result

        return logging_function

    return __logger


def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger(path)
        def hello_world():
            return 'Hello World'

        @logger(path)
        def summator(a, b=0):
            return a + b

        @logger(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:

        assert os.path.exists(path), f'файл {path} должен существовать'

        with open(path, "r+t", encoding="utf-8") as log_file:
            log_file_content = log_file.read()

        assert 'summator' in log_file_content, 'должно записаться имя функции'

        for item in (4.3, 2.2, 6.5):
            assert str(item) in log_file_content, f'{item} должен быть записан в файл'


if __name__ == '__main__':
    test_2()


#               Задание третье - взято из прошлой работы по итераторам и генераторам
@logger("from_the_past.log")
def old_test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        pass


@logger("from_the_past.log")
def old_test_4():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        pass


@logger("from_the_past.log")
def dreary_unpacker(list_of_lists):
    full_list = []

    @logger("from_the_past.log")
    def for_nested(box_with_values):
        for value in box_with_values:
            if isinstance(value, (list, tuple, set)):
                for_nested(value)
            elif isinstance(value, dict):
                for_dict(value)
            else:
                full_list.append(value)

    @logger("from_the_past.log")
    def for_dict(book):
        for value in book.values():
            if isinstance(value, (list, tuple, set)):
                for_nested(value)
            elif isinstance(value, dict):
                for_dict(value)
            else:
                full_list.append(value)

    for list_ in list_of_lists:
        if isinstance(list_, (list, tuple, set)):
            for_nested(list_)
        elif isinstance(list_, dict):
            for_dict(list_)
        else:
            full_list.append(list_)

    return full_list


@logger("from_the_past.log")
def flat_generator(list_of_lists):
    yield from dreary_unpacker(list_of_lists)


if __name__ == '__main__':
    old_test_2()
    old_test_4()

