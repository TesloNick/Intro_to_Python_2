import sys

def find_name_by_email(email, tsv_file_path='employees.tsv'):

    with open(tsv_file_path, 'r') as tsv_file:
        lines = tsv_file.readlines()

    # Пропускаем заголовок
    for line in lines[1:]:
        parts = line.strip().split('\t')
        if len(parts) != 3:
            continue
        name, surname, stored_email = parts
        if stored_email == email:
            return f"Dear {name}, welcome to our team! We are sure that it will be a pleasure to work with you. That’s a precondition for the professionals that our company hires."

    return None  # Если email не найден

def generate_letter(email):

    message = find_name_by_email(email)
    if message:
        print(message)
    else:
        print(f"Адрес электронной почты {email} не найден в базе данных.")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Запуск: python3 letter_starter.py email")
        sys.exit(1)
    generate_letter(sys.argv[1])
