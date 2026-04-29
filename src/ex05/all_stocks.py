import sys

def process_query(query):
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }

    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }

    # Разбиваем строку по запятым и очищаем от пробелов, табуляций, переводов строки
    items = [item.strip() for item in query.split(',')]

    # Проверяем на наличие пустых элементов (включая пробелы)
    # Если в строке было ,, или , , -> после strip() получится пустой элемент ''
    #   'TSLA,, apple' → ['TSLA', '', ' apple']
    if any(item == '' for item in items):
        return  # Если есть пустой элемент — ничего не выводим

    for item in items:
        # Приведение к нижнему регистру для корректного сравнения
        item_lower = item.lower()

        # Поиск по названию компании
        found_company = None
        for company in COMPANIES:
            if company.lower() == item_lower:
                found_company = company
                break

        if found_company:
            ticker = COMPANIES[found_company]
            price = STOCKS[ticker]
            print(f"{found_company} stock price is {price}")
            continue

        # Поиск по тикеру
        found_ticker = None
        for ticker in STOCKS:
            if ticker.lower() == item_lower:
                found_ticker = ticker
                break

        if found_ticker:
            company_name = None
            for company, tick in COMPANIES.items():
                if tick == found_ticker:
                    company_name = company
                    break
            if company_name:
                print(f"{found_ticker} is a ticker symbol for {company_name}")
            else:
                # Доп проверки краевого случая
                print(f"{found_ticker} is a ticker symbol (company name not found)")
            continue

        # Если не найдено
        print(f"{item} is an unknown company or an unknown ticker symbol")



def main():
    if len(sys.argv) != 2:
        return
    query = sys.argv[1]
    process_query(query)


if __name__ == '__main__':
    main()
