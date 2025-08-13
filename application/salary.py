from datetime import datetime
from logger_simple import logger

@logger
def calculate_salary(department: str = 'general'):
    """
    Демонстрационная функция: рассчитывает зарплату по департаменту.
    Возвращает строковый статус.
    """
    print("Функция calculate_salary вызвана")
    print("Дата вызова:", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    return f"salary_ok:{department}"
