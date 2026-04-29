import sys

def get_call_center_list(clients, recipients):
    """
    Возвращает список клиентов, которые ещё не получили рекламное письмо.
    """
    # set(clients) автоматически удаляет дубликаты
    clients_set = set(clients)
    recipients_set = set(recipients)
    # Множество в список (порядок элемнтов не гарантирован)
    return list(clients_set - recipients_set)

def get_potential_clients_list(participants, clients):
    """
    Возвращает список участников, которые не являются клиентами.
    """
    participants_set = set(participants)
    clients_set = set(clients)
    return list(participants_set - clients_set)

def get_loyalty_program_list(clients, participants):
    """
    Возвращает список клиентов, которые не участвовали в мероприятии.
    """
    clients_set = set(clients)
    participants_set = set(participants)
    return list(clients_set - participants_set)

def main(task):
    """
    Основная функция, выполняющая задачу в зависимости от переданного аргумента.
    """
    clients = [
        'andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
        'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
        'elon@paypal.com', 'jessica@gmail.com'
    ]
    participants = [
        'walter@heisenberg.com', 'vasily@mail.ru',
        'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
        'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com'
    ]
    recipients = [
        'andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is'
    ]

    if task == 'call_center':
        result = get_call_center_list(clients, recipients)
    elif task == 'potential_clients':
        result = get_potential_clients_list(participants, clients)
    elif task == 'loyalty_program':
        result = get_loyalty_program_list(clients, participants)
    else:
        raise ValueError(f"Unknown: {task}")

    return result

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Ошибка: требуется один аргумент — название задачи (call_center, potential_clients, loyalty_program)")
        sys.exit(1)

    try:
        result = main(sys.argv[1])
        print(result)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
