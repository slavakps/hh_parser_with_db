from typing import List, Tuple


def user_choice() -> dict:
    user_choice_dict = {"avg_salary": False, "higher_salary": False, "keyword": None}
    choice_avg_sal = input("Посчитать среднюю зарплату?")
    if choice_avg_sal.lower() == "да":
        user_choice_dict["avg_salary"] = True
    choice_high_sal = input("Показать список вакансий, у которых зарплата выше средней")
    if choice_high_sal.lower() == "да":
        user_choice_dict["higher_salary"] = True
    choice_with_keyword = input("Искать по ключевому слову?")
    if choice_with_keyword.lower() == "да":
        input_user_kw = input("Введите ключевое слово")
        user_choice_dict["keyword"] = input_user_kw
    return user_choice_dict


def print_companies_and_vacancies(data: List[Tuple[str, int]]) -> None:
    print("\nКомпании и количество вакансий:")
    for company, count in data:
        print(f"Компания: {company} — вакансий: {count}")


def print_all_vacancies(data: List[Tuple]) -> None:
    print("\nСписок вакансий:\n")
    for company, title, salary_from, salary_to, url in data:
        salary = "не указана"
        if salary_from and salary_to:
            salary = f"{salary_from // 100} – {salary_to // 100} ₽"

        print(
            f"""
Компания: {company}
Вакансия: {title}
Зарплата: {salary}
Ссылка: {url}
{'-'*40}
        """
        )


def print_avg_salary(avg_salary: int | None) -> None:
    if avg_salary is None:
        print("Средняя зарплата не найдена.")
    else:
        print(f"\nСредняя зарплата: {avg_salary // 100} ₽")


def print_higher_salary_vacancies(data: List[Tuple]) -> None:
    print("\nВакансии с зарплатой выше средней:\n")
    for company, title, salary_from, salary_to, url in data:
        print(
            f"""
Компания: {company}
Вакансия: {title}
Зарплата: {salary_from // 100} – {salary_to // 100} ₽
Ссылка: {url}
{'-'*40}
        """
        )


def print_keyword_vacancies(keyword: str, data: List[Tuple]) -> None:
    print(f"\nВакансии по ключевому слову «{keyword}»:\n")
    if not data:
        print("Ничего не найдено.")
        return

    for company, title, salary_from, salary_to, url in data:
        salary = "не указана"
        if salary_from and salary_to:
            salary = f"{salary_from // 100} – {salary_to // 100} ₽"

        print(
            f"""
Компания: {company}
Вакансия: {title}
Зарплата: {salary}
Ссылка: {url}
{'-'*40}
        """
        )
