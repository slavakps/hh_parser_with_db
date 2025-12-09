from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER
from db.db_creator import create_database, create_tables
from db.db_manager import DBManager
from services.data_loader import load_data
from services.user_interface import (print_all_vacancies, print_avg_salary,
                                     print_companies_and_vacancies,
                                     print_higher_salary_vacancies,
                                     print_keyword_vacancies)


def main() -> None:
    create_database(DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT)
    create_tables(DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT)

    companies = [
        "Яндекс",
        "Сбер",
        "Авито",
        "Tinkoff",
        "VK",
        "Ozon",
        "Wildberries",
        "МТС",
        "Tele2",
        "2gis",
    ]

    load_data(companies)

    db = DBManager(DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT)

    print_companies_and_vacancies(db.get_companies_and_vacancies_count())
    print_all_vacancies(db.get_all_vacancies())

    avg_salary = db.get_avg_salary()
    print_avg_salary(avg_salary)

    print_higher_salary_vacancies(db.get_vacancies_with_higher_salary())
    print_keyword_vacancies("python", db.get_vacancies_with_keyword("python"))

    db.close()


if __name__ == "__main__":
    main()
