from datetime import datetime

from application.salary import calculate_salary
from application.db.people import get_employees
import requests

def main():
    print(f"Текущая дата: {datetime.now()}")

    calculate_salary()
    get_employees()

    # просто проверка работы requests
    response = requests.get("https://httpbin.org/get")
    print("Статус запроса:", response.status_code)

if __name__ == '__main__':
    main()

