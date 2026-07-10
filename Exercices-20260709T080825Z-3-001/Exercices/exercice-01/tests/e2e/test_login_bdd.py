import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from tests.e2e.conftest import _create_driver

scenarios("features/login.feature")

pytestmark = pytest.mark.e2e


@pytest.fixture
def driver():
  """Le scenario BDD utilise Chrome (pytest-bdd ne parametre pas le driver)."""
  browser = _create_driver("chrome")
  yield browser
  browser.quit()


@pytest.fixture
def bdd_context() -> dict:
  return {}


@given("je suis sur la page de connexion")
def je_suis_sur_la_page_de_connexion(
  bdd_context: dict,
  driver,
  base_url,
) -> None:
  bdd_context["login_page"] = LoginPage(driver, base_url).open()


@when(
  parsers.parse(
    'je me connecte avec l\'email "{email}" et le mot de passe "{password}"'
  )
)
def je_me_connecte(
  bdd_context: dict,
  email: str,
  password: str,
) -> None:
  login_page: LoginPage = bdd_context["login_page"]
  bdd_context["dashboard"] = login_page.login(email, password)


@then("je vois mon tableau de bord")
def je_vois_mon_tableau_de_bord(bdd_context: dict) -> None:
  dashboard: DashboardPage = bdd_context["dashboard"]
  assert dashboard.is_displayed(), "Le tableau de bord n'est pas affiche apres un login valide"
  assert "tableau de bord" in dashboard.title_text().lower(), (
    f"Titre inattendu : {dashboard.title_text()!r}"
  )
