from typing import Any, List, Optional, Tuple

import psycopg2


class DBManager:
    """
    Класс для работы с базой данных PostgreSQL.
    Содержит методы для получения данных о компаниях и вакансиях.
    """

    def __init__(
        self,
        db_name: str,
        user: str,
        password: str,
        host: str = "localhost",
        port: int = 5432,
    ) -> None:
        """
        Создаёт подключение к базе данных.

        :param db_name: название базы данных
        :param user: пользователь PostgreSQL
        :param password: пароль пользователя
        :param host: хост
        :param port: порт
        """
        self.conn = psycopg2.connect(
            dbname=db_name,
            user=user,
            password=password,
            host=host,
            port=port,
        )

    def get_companies_and_vacancies_count(self) -> List[Tuple[str, int]]:
        """
        Получает список всех компаний и количество вакансий у каждой компании.
        """
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    c.company_name,
                    COUNT(v.id)
                FROM companies c
                JOIN vacancies v ON c.id = v.company_id
                GROUP BY c.company_name
                ORDER BY COUNT(v.id) DESC;
            """
            )
            return cur.fetchall()

    def get_all_vacancies(self) -> List[Tuple[Any, ...]]:
        """
        Получает список всех вакансий с указанием:
        - названия компании
        - названия вакансии
        - зарплаты (from, to)
        - ссылки на вакансию

        :return: список вакансий
        """
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    c.company_name,
                    v.title,
                    v.salary_from,
                    v.salary_to,
                    v.url
                FROM vacancies v
                JOIN companies c ON v.company_id = c.id;
            """
            )
            return cur.fetchall()

    def get_avg_salary(self) -> Optional[int]:
        """
        Получает среднюю зарплату по вакансиям (только где указаны from и to).

        :return: средняя зарплата или None
        """
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT AVG((salary_from + salary_to) / 2)
                FROM vacancies
                WHERE salary_from IS NOT NULL
                  AND salary_to IS NOT NULL;
            """
            )
            result = cur.fetchone()[0]
            return int(result) if result is not None else None

    def get_vacancies_with_higher_salary(self) -> List[Tuple[Any, ...]]:
        """
        Получает список вакансий, у которых зарплата выше средней по всем вакансиям.

        :return: список вакансий
        """
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    c.company_name,
                    v.title,
                    v.salary_from,
                    v.salary_to,
                    v.url
                FROM vacancies v
                JOIN companies c ON v.company_id = c.id
                WHERE v.salary_from IS NOT NULL
                  AND v.salary_to IS NOT NULL
                  AND (v.salary_from + v.salary_to) / 2 >
                      (
                          SELECT AVG((salary_from + salary_to) / 2)
                          FROM vacancies
                          WHERE salary_from IS NOT NULL
                            AND salary_to IS NOT NULL
                      );
            """
            )
            return cur.fetchall()

    def get_vacancies_with_keyword(self, keyword: str) -> List[Tuple[Any, ...]]:
        """
        Получает список вакансий, в названии которых содержится ключевое слово.

        :param keyword: ключевое слово для поиска
        :return: список вакансий
        """
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    c.company_name,
                    v.title,
                    v.salary_from,
                    v.salary_to,
                    v.url
                FROM vacancies v
                JOIN companies c ON v.company_id = c.id
                WHERE v.title ILIKE %s;
            """,
                (f"%{keyword}%",),
            )
            return cur.fetchall()

    def close(self) -> None:
        """Закрывает соединение с базой данных."""
        self.conn.close()
