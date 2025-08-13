import datetime as dt
import functools

def logger(old_function):
    """
    Декоратор логирует в файл 'main.log':
    - дату и время вызова,
    - имя функции,
    - позиционные/именованные аргументы,
    - возвращаемое значение.
    """
    log_path = 'main.log'

    @functools.wraps(old_function)
    def new_function(*args, **kwargs):
        result = old_function(*args, **kwargs)
        stamp = dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        line = f"{stamp} | {old_function.__name__} | args={args} kwargs={kwargs} | return={result}\n"
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(line)
        return result

    return new_function
