def convert_csv_to_tsv(input_path, output_path):
    # Открываем входной файл в режиме чтения с кодировкой UTF-8
    with open(input_path, 'r', encoding='utf-8') as infile:
        # Считываем все строки
        lines = infile.readlines()

    with open(output_path, 'w', encoding='utf-8') as outfile:
        for line in lines:
            # Удаляем пробелы и переносы в начале и конце строки
            # Разделяем строку по запятым на отдельные поля
            fields = line.strip().split(',')
            # Объединяем поля через табуляцию и записываем в файл
            outfile.write('\t'.join(fields) + '\n')

def main():
    input_file = 'ds.csv'
    output_file = 'ds.tsv'
    convert_csv_to_tsv(input_file, output_file)
    print(f"Файл успешно конвертирован в {output_file}")

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        # Если возникает ошибка, выводим её описание
        print(f"Произошла ошибка: {str(e)}")
