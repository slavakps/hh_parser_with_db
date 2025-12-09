CREATE TABLE IF NOT EXISTS companies (
    id SERIAL PRIMARY KEY,
    company_name TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS vacancies (
    id SERIAL PRIMARY KEY,
    company_id INT REFERENCES companies(id),
    title TEXT NOT NULL,
    salary_from INT,
    salary_to INT,
    url TEXT
);
