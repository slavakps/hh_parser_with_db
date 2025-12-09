import psycopg2


def create_database(
    db_name: str, user: str, password: str, host: str, port: int
) -> None:
    """
    Создаёт базу данных.
    """
    conn = psycopg2.connect(
        dbname="postgres", user=user, password=password, host=host, port=port
    )
    conn.autocommit = True

    with conn.cursor() as cur:
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
        exists = cur.fetchone()

        if not exists:
            cur.execute(f"CREATE DATABASE {db_name}")

    conn.close()


def create_tables(db_name: str, user: str, password: str, host: str, port: int) -> None:
    """
    Создаёт таблицы companies и vacancies.
    """
    conn = psycopg2.connect(
        dbname=db_name, user=user, password=password, host=host, port=port
    )

    with conn:
        with conn.cursor() as cur:
            # Таблица компаний
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS companies (
                    id SERIAL PRIMARY KEY,
                    company_name TEXT UNIQUE NOT NULL
                )
            """
            )

            # Таблица вакансий
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS vacancies (
                    id SERIAL PRIMARY KEY,
                    company_id INT NOT NULL REFERENCES companies(id),
                    title TEXT NOT NULL,
                    salary_from INT,
                    salary_to INT,
                    url TEXT UNIQUE
                )
            """
            )

    conn.close()
