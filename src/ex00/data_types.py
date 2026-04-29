def data_types():
    # Объявляем переменные разных типов
    var_int = 42
    var_str = "Hello"
    var_float = 3.14
    var_bool = True
    var_list = [1, 2, 3]
    var_dict = {"a": 1}
    var_tuple = (1, 2, 3)
    var_set = {1, 2, 3}

    # Собираем в список имена типов
    # __name__ — предопределённый атрибут, встроенный в Python
    types = [
        type(var_int).__name__,
        type(var_str).__name__,
        type(var_float).__name__,
        type(var_bool).__name__,
        type(var_list).__name__,
        type(var_dict).__name__,
        type(var_tuple).__name__,
        type(var_set).__name__
    ]

    # Сборка строки
    result = "[" + ", ".join(types) + "]"
    print(result)



if __name__ == '__main__':
    data_types()
