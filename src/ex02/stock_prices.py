import sys

def get_stock_price(company_name):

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

    # Приводим название компании к тому же регистру, что и в словаре
    company_name = company_name.strip().capitalize()

    # Проверяем, есть ли компания в словаре COMPANIES
    if company_name in COMPANIES:
        ticker = COMPANIES[company_name]
        return STOCKS[ticker]
    else:
        return None

def main():
    # Проверяем количество аргументов
    # argv[0] - всегда имя скрипта
    if len(sys.argv) != 2:
        return  # Ничего не делаем, если аргументов нет или их больше одного

    company_name = sys.argv[1]
    price = get_stock_price(company_name)

    if price is not None:
        print(price)
    else:
        print("Unknown company")

if __name__ == '__main__':
    main()
