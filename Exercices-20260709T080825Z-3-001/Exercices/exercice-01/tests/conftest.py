import os
from dataclasses import dataclass
from uuid import uuid4

import pytest
from dotenv import load_dotenv
from faker import Faker

from app.inscription import creer_compte, supprimer_compte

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

