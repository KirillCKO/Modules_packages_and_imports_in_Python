from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':
    status = calculate_salary(department='analytics')
    employees = get_employees(active_only=False)

    print("Статус расчёта:", status)
    print("Сотрудники:", employees)
    print("Готово. Смотри 'main.log' или указанный файл логов.")
