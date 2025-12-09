from db.db import get_connection


def insert_company(company_name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO companies (company_name)
        VALUES (%s)
        ON CONFLICT (company_name) DO NOTHING
        RETURNING id;
        """,
        (company_name,),
    )

    result = cur.fetchone()
    conn.commit()

    if result:
        company_id = result[0]
    else:
        cur.execute("SELECT id FROM companies WHERE company_name = %s", (company_name,))
        company_id = cur.fetchone()[0]

    cur.close()
    conn.close()

    return company_id


def insert_vacancy(company_id, vacancy):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO vacancies
        (company_id, title, salary_from, salary_to, url)
        VALUES (%s, %s, %s, %s, %s) 
        ON CONFLICT (url) DO NOTHING
        """,
        (
            company_id,
            vacancy["vacancy"],
            vacancy["salary"]["from"] if vacancy["salary"] else None,
            vacancy["salary"]["to"] if vacancy["salary"] else None,
            vacancy["url"],
        ),
    )

    conn.commit()
    cur.close()
    conn.close()
