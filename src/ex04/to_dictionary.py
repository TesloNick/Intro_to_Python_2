def to_dictionary():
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

    # Создаём словарь, где ключ — число, значение — список стран
    # У разных ключей словаря может быть разное количество данных
    result_dict = {}
    for country, number in list_of_tuples:
        if number not in result_dict:
            result_dict[number] = []
        result_dict[number].append(country)

    # Выводим содержимое словаря в требуемом формате
    for number in result_dict:
        for country in result_dict[number]:
            print(f"'{number}' : '{country}'")

if __name__ == '__main__':
    to_dictionary()

"""
Если версия Python ≥ 3.7:
Порядок вывода будет совпадать с порядком добавления ключей в словарь.
То есть если сперва добавил ключ '25', потом '132', то и выводиться они будут в этом порядке.

Если Python ≤ 3.5:
Порядок может быть любым — зависит от хешей ключей и внутренней организации словаря.
"""
