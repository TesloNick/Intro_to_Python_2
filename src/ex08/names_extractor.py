import sys

def extract_names_and_save(email_file_path):

    # Открываем в режиме чтения, читаем всё содержимое file.read(), делим текст по символу \n
    with open(email_file_path, 'r') as file:
        # Список строк
        emails = file.read().split('\n')

    employees_data = []
    for email in emails:
        if not email:  # Пропускаем пустые строки
            continue
        # Разбиваем email на части: берём часть до @
        local_part = email.split('@')[0]  # Теперь это строка: 'ivan.petrov'
        name, surname = local_part.split('.')  # Теперь можно split('.')
        # Приводим к заглавной букве
        name = name.capitalize()
        surname = surname.capitalize()
        employees_data.append(f"{name}\t{surname}\t{email}")

    # Сохраняем в файл employees.tsv
    with open('employees.tsv', 'w') as tsv_file:
        tsv_file.write('Name\tSurname\tE-mail\n')   # Заголовок
        tsv_file.write('\n'.join(employees_data))   # Объединяем все строки из employees_data через \n и записываем в файл

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Запуск: python3 names_extractor.py FileWithEmails")
        # Завершение программы с кодом 1(ошибка)
        sys.exit(1)
    extract_names_and_save(sys.argv[1])
