from application.salary import *
from application.db.people import *
from datetime import datetime


if __name__ == '__main__':
    print(f"Текущая дата: {datetime.now()}")

    calculate_salary()
    get_employees()