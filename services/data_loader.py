from typing import Any, Dict, List

import requests

from db.insert import insert_company, insert_vacancy

HH_API_URL = "https://api.hh.ru/vacancies"
PER_PAGE = 20


def get_companies(company):
    url = "https://api.hh.ru/employers"
    params = {"text": company, "sort_by": "by_vacancies_open"}

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json().get("items", [])[0]

    return {"name": data.get("name"), "id": data.get("id")}


def get_vacancies_from_hh(company_id) -> List[Dict[str, Any]]:
    """
    Получает вакансии компании с hh.ru.
    """

    params = {"employer_id": company_id, "per_page": PER_PAGE, "page": 0}

    response = requests.get(HH_API_URL, params=params)
    response.raise_for_status()

    return response.json().get("items", [])


def load_data(companies: List[str]) -> None:
    """
    Загружает вакансии компаний из HH и сохраняет их в базу данных.
    """
    for company in companies:
        company_data = get_companies(company)
        vacancies = get_vacancies_from_hh(company_data.get("id"))
        company_id = insert_company(company_data.get("name"))

        if not vacancies:
            continue

        for vacancy in vacancies:

            insert_vacancy(
                company_id=company_id,
                vacancy={
                    "vacancy": vacancy["name"],
                    "salary": vacancy.get("salary"),
                    "url": vacancy["alternate_url"],
                },
            )
