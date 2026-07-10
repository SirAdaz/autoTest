import os
from dataclasses import dataclass
from uuid import uuid4

import pytest
from dotenv import load_dotenv
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from app.inscription import creer_compte, supprimer_compte
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

load_dotenv()


@dataclass(frozen=True)
class TestConfig:
  base_url: str
  test_user_email: str
  test_user_password: str
  payment_api_url: str
  faker_seed: int


@pytest.fixture(scope="session")
def config() -> TestConfig:
  return TestConfig(
    base_url=os.getenv("BASE_URL", "http://localhost:8000"),
    test_user_email=os.getenv("TEST_USER_EMAIL", "eleve.test@codeunmax.fr"),
    test_user_password=os.getenv("TEST_USER_PASSWORD", "Test1234!"),
    payment_api_url=os.getenv(
      "PAYMENT_API_URL",
      "https://paiement.codeunmax.fr/charge",
    ),
    faker_seed=int(os.getenv("FAKER_SEED", "42")),
  )


@pytest.fixture
def base_url(config: TestConfig) -> str:
  return config.base_url


@pytest.fixture
def payment_api_url(config: TestConfig) -> str:
  return config.payment_api_url


def _headless_enabled() -> bool:
  return os.getenv("HEADLESS", "true").lower() in ("1", "true", "yes")


@pytest.fixture
def driver():
  options = Options()
  if _headless_enabled():
    options.add_argument("--headless=new")
  options.add_argument("--no-sandbox")
  options.add_argument("--disable-dev-shm-usage")

  browser = webdriver.Chrome(options=options)
  yield browser
  browser.quit()


@pytest.fixture
def faker_instance(config: TestConfig) -> Faker:
  fake = Faker("fr_FR")
  Faker.seed(config.faker_seed)
  return fake


@pytest.fixture
def apprenant(faker_instance: Faker, config: TestConfig) -> dict[str, str]:
  unique = uuid4().hex[:8]
  data = {
    "nom": faker_instance.name(),
    "email": f"{unique}.{faker_instance.user_name()}@codeunmax.fr",
    "mot_de_passe": faker_instance.password(length=12, special_chars=True),
  }
  creer_compte(data["email"], data["mot_de_passe"], config.base_url)
  yield data
  supprimer_compte(data["email"], config.base_url)


@pytest.fixture
def session_connectee(driver, config: TestConfig) -> DashboardPage:
  login_page = LoginPage(driver, config.base_url)
  dashboard = login_page.open().login(
    config.test_user_email,
    config.test_user_password,
  )
  assert dashboard.is_displayed(), "La fixture session_connectee n'a pas pu se connecter"
  return dashboard
