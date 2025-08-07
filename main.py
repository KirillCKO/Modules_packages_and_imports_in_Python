from application.salary import calculate_salary
from application.db.people import get_employees
import requests

if __name__ == '__main__':
    print('main.py is running')
    print('Версия requests:', requests.__version__)
    calculate_salary()
    get_employees()
