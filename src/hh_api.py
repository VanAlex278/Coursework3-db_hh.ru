import requests


def load_data_hh(company_id: int):
    """Получает данных о компании по её ID."""

    base_url = "https://api.hh.ru"
    response = requests.get(f"{base_url}/employers/{company_id}")
    data_employer = response.json()
    return data_employer


def get_vacancies(employer_id: str):
    """Получает вакансии конкретной компании по её ID."""

    base_url = "https://api.hh.ru/vacancies"
    base_headers = {"User-Agent": "HH-User-Agent"}
    params = {"employer_id": employer_id, "page": 0, "per_page": 100}
    response = requests.get(base_url, headers=base_headers, params=params, timeout=10)
    data_vacancies = response.json()
    return data_vacancies


if __name__ == "__main__":
    company_id = 4664429
    data_word = get_vacancies("python")
    print(data_word)

