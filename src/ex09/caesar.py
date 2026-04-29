import sys


def caesar_cipher(text, shift, mode):

    # Проверяем наличие кириллицы
    CYRILLIC = set('абвгдеёжзийклмнопрстуфхцчшщъыьэюя')

    if any(char.lower() in CYRILLIC for char in text):
        # Принудительный вызов исключения
        raise ValueError("The script does not support your language yet.")

    result = ""

    # Для декодирования инвертируем сдвиг
    if mode == "decode":
        shift = -shift

    for char in text:
        # ord(char) ASCII‑код буквы
        # chr - получение символа по коду
        # -1 % 26 = 25
        if 'a' <= char <= 'z':
            result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        elif 'A' <= char <= 'Z':
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            result += char
    return result

def main():

    # Проверяем количество аргументов
    if len(sys.argv) != 4:
        print("Ошибка: ожидается 3 аргумента: режим, текст, сдвиг")
        sys.exit(1)

    mode = sys.argv[1]
    text = sys.argv[2]

    # Проверяем корректность режима
    if mode not in ["encode", "decode"]:
        print("Ошибка: режим должен быть 'encode' или 'decode'")
        sys.exit(1)

    # Преобразуем сдвиг в число
    try:
        shift = int(sys.argv[3])
    except ValueError:
        print("Ошибка: сдвиг должен быть целым числом")
        sys.exit(1)

    try:
        result = caesar_cipher(text, shift, mode)
        print(result)
    except ValueError as e:
        print(f"    {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
