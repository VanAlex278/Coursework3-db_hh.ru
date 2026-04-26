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