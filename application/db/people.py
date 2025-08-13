from datetime import datetime
from logger_simple import logger


@logger
def get_employees(active_only: bool = True):
    """
    Демонстрационная функция: получает список сотрудников.
    Возвращает список имён.
    """
    print("Функция get_employees вызвана")
    print("Дата вызова:", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    employees = ["Ivanov Ivan", "Petrova Maria"]
    return employees if active_only else employees + ["Sidorov Pavel (inactive)"]
