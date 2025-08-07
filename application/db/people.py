from datetime import datetime

def get_employees():
    print("Функция get_employees вызвана")
    print("Дата вызова:", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
