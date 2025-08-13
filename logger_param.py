import os
import datetime as dt
import functools

def logger(path):
    """
    Параметризованный декоратор.
    Пишет логи в указанный файл 'path' в формате:
    <timestamp> | <func_name> | args=... kwargs=... | return=...

    Если в path есть директория (например, 'logs/app.log'),
    она будет создана автоматически.
    """
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    def __logger(old_function):
        @functools.wraps(old_function)
        def new_function(*args, **kwargs):
            result = old_function(*args, **kwargs)
            stamp = dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            line = f"{stamp} | {old_function.__name__} | args={args} kwargs={kwargs} | return={result}\n"
            with open(path, 'a', encoding='utf-8') as f:
                f.write(line)
            return result
        return new_function

    return __logger
