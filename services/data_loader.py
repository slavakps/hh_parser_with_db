from typing import Any, Dict, List

import requests

from db.insert import insert_company, insert_vacancy

HH_API_URL = "https://api.hh.ru/vacancies"
PER_PAGE = 20


def get_vacancies_from_hh(company_name: str) -> List[Dict[str, Any]]:
    """
    Получает вакансии компании с hh.ru.

    :param company_name: название компании
    :return: список вакансий
    """

    params = {"text": company_name, "per_page": PER_PAGE, "page": 0}

    response = requests.get(HH_API_URL, params=params)
    response.raise_for_status()

    return response.json().get("items", [])


def load_data(companies: List[str]) -> None:
    """
    Загружает вакансии компаний из HH и сохраняет их в базу данных.
    """
    for company in companies:
        vacancies = get_vacancies_from_hh(company)

        if not vacancies:
            continue

        for vacancy in vacancies:
            company_id = insert_company(company)

            insert_vacancy(
                company_id=company_id,
                vacancy={
                    "vacancy": vacancy["name"],
                    "salary": vacancy.get("salary"),
                    "url": vacancy["alternate_url"],
                },
            )
