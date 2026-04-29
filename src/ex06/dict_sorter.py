def sort_countries():
    list_of_tuples = [
        ('Russia', '25'),
        ('France', '132'),
        ('Germany', '132'),
        ('Spain', '178'),
        ('Italy', '162'),
        ('Portugal', '17'),
        ('Finland', '3'),
        ('Hungary', '2'),
        ('The Netherlands', '28'),
        ('The USA', '610'),
        ('The United Kingdom', '95'),
        ('China', '83'),
        ('Iran', '76'),
        ('Turkey', '65'),
        ('Belgium', '34'),
        ('Canada', '28'),
        ('Switzerland', '26'),
        ('Brazil', '25'),
        ('Austria', '14'),
        ('Israel', '12')
    ]

    # Создаём словарь из списка кортежей
    # Генератор словаря {ключ: значение for элемент in итерируемый_объект if условие} + распаковка кортежа
    country_dict = {country: int(number) for country, number in list_of_tuples}

    # Получаем пары (страна, число)
    # Итератор (можно перебирать в цикле, но нельзя индексировать как items[0]), каждая пара - кортеж
    items = country_dict.items()

    # Сортируем страны: сначала по числам (убывание), затем по названию/стране (алфавитный порядок при равенстве чисел)
    # lambda -> lambda x: (-x[1], x[0]) означает: Взять элемент x (это кортеж (страна, число)) -> Вернуть кортеж (-число, страна)
    sorted_items = sorted(items, key=lambda x: (-x[1], x[0]))

    # Выводим только названия стран
    for country, value in sorted_items:
        print(country)


if __name__ == '__main__':
    sort_countries()
