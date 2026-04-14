from locust import HttpUser, task, between, events
import random
from faker import Faker

fake = Faker('ru_RU')

# Сообщение о запуске
@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    print("\n" + "="*60)
    print("🚀 Locust UI доступен по адресу: http://localhost:8089")
    print("="*60 + "\n")


class ApexSelectUser(HttpUser):
    """
    Сценарий для обычного пользователя (соискателя)
    """

    wait_time = between(2, 5)

    test_users = [
        {"username": "testuser1", "password": "TestPass123!"},
        {"username": "testuser2", "password": "TestPass123!"},
        {"username": "testuser3", "password": "TestPass123!"},
    ]

    @task(5)
    def view_homepage(self):
        """Просмотр главной страницы с вакансиями"""
        # С разными параметрами поиска
        search_queries = ["", "Python", "Java", "Frontend", "Backend"]
        employment_types = ["", "full-time", "part-time", "contract"]
        experience_levels = ["", "junior", "middle", "senior"]

        self.client.get("/", params={
            "search": random.choice(search_queries),
            "employment_type": random.choice(employment_types),
            "experience": random.choice(experience_levels),
            "is_remote": random.choice(["", "true"])
        })

    @task(3)
    def view_vacancy_detail(self):
        """Просмотр детальной страницы вакансии"""
        # Тестируем разные ID вакансий
        vacancy_ids = [1, 2, 3, 4, 5]
        vacancy_id = random.choice(vacancy_ids)
        self.client.get(f"/vacancies/{vacancy_id}/")
