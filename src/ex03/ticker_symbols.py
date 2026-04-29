import sys

def setup_data():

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

    return COMPANIES, STOCKS

def find_by_ticker(ticker):

    COMPANIES, STOCKS = setup_data()

    # Нормализация ввода (Верхний регистр)
    ticker = ticker.strip().upper()

    # Проверяем, есть ли тикер в STOCKS
    if ticker not in STOCKS:
        return None

    # Находим компанию по тикеру (обратный поиск в COMPANIES)
    company_name = None
    # COMPANIES.items() возвращает список пар (название компании, тикер) и *распаковывает в переменные*
    for name, tick in COMPANIES.items():
        if tick == ticker:
            company_name = name
            break

    if company_name is None:
        return None  # Тикер есть в STOCKS, но нет в COMPANIES

    price = STOCKS[ticker]
    return company_name, price

def main():
    # Проверяем количество аргументов
    if len(sys.argv) != 2:
        return  # Ничего не делаем, если аргументов нет или их больше одного

    ticker = sys.argv[1]
    result = find_by_ticker(ticker) # Кортеж

    if result:
        company_name, price = result # Распаковка кортежа
        print(f"{company_name} {price}")
    else:
        print("Unknown ticker")

if __name__ == '__main__':
    main()
