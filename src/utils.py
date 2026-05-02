import psycopg2
from config import config


def create_database():
    """Создает базу данных и таблиц: vacancies и companies."""

    params = config("../database.ini", "postgresql")
    conn = psycopg2.connect(params)
    try:
        with conn.cursor() as cur:
            cur.execute("""CREATE DATABASE hh_data_db""")
            conn.commit()
            cur.execute("""
                CREATE TABLE companies (
                company_id INTEGER PRIMARY KEY,
                name VARCHAR(255) IS NOT NULL,
                url VARCHAR(255),
                description TEXT);               
                """)
            cur.execute("""
                 CREATE TABLE vacancies (
                 vacancy_id INTEGER,
                 name VARCHAR(255) IS NOT NULL,
                 salary NUMERIC,
                 company INTEGER REFERENCES companies(company_id),
                 url VARCHAR(255),
                 description TEXT                
                 """)
            conn.commit()

    finally:
        conn.close()


def load_company_to_database(data_company):
    """Загружает данные о компании с hh.ru в базу данных"""

    params = config("../database.ini", "postgresql")
    conn = psycopg2.connect(params)
    try:
        with conn.cursor() as cur:
            cur.execute("""INSERT INTO vacancies (company_id, name,  url, description)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (company_id) DO UPDATE SET
            """,
                (
                    int(data_company['id']),
                    data_company['name'],
                    data_company['site_url'],
                    data_company['description']
                )
            )
            conn.commit()
    finally:
        conn.close()


def load_vacancy_to_database(data_vacancy):
    """Загружает данные о вакансиях с hh.ru в базу данных"""

    params = config("../database.ini", "postgresql")
    conn = psycopg2.connect(params)
    try:
        with conn.cursor() as cur:
            for vacancy in data_vacancy:
                cur.execute("""INSERT INTO companies (vacancy_id, name, salary, company, url, description)
                                VALUES (%s, %s, %s, %s, %s, %s)
                                ON CONFLICT (vacancy_id) DO NOTHING
                            """,
                            (
                                int(vacancy['id']),
                                vacancy['name'],
                                vacancy['salary'],
                                vacancy['salary'],
                                vacancy['alternate_url'],
                                vacancy['description']
                            )
                            )

            conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    pass

    # print(params)
