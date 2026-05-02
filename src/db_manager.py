class DBManager:
    """Класс для взаимодействия с базой данных PostgreSQL."""

    def __init__(self)-> None:
        pass

    def get_companies_and_vacancies_count(self):
        """Возвращает список компаний и количество вакансий у каждой компании."""
        pass

    def get_all_vacancies(self):
        """Возвращает список всех вакансий с информацией (указанием компании, должности, зарплаты, валюты и ссылки)."""
        pass

    def get_avg_salary(self) -> float:
        """Возвращает среднюю зарплату по вакансиям."""
        pass

    def get_vacancies_with_higher_salary(self):
        """Возвращает вакансии, у которых средняя зарплата выше средней по всем вакансиям."""
        pass

    def get_vacancies_with_keyword(self, keyword: str):
        """Возвращает вакансии, в названии которых есть ключевое слово."""
        pass

    # params = config("../database.ini", "postgresql")
    # conn = psycopg2.connect(params)
    # try:
    #     with conn.cursor() as cur:
    #         cur.execute("CREATE DATABASE hh_data_db")
    #
    #         conn.commit()
    #         cur.execute("INSERT INTO user_account VALUES (%s, %s)", (8, "Sam"))
    #         cur.execute("SELECT * FROM user_account")
    #         conn.commit()
    #
    #         rows = cur.fetchall()
    #         for row in rows:
    #             print(row)