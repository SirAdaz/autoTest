import pytest

from pages.login_page import LoginPage


@pytest.mark.e2e
def test_login_valide_affiche_tableau_de_bord(driver, base_url):
  dashboard = LoginPage(driver, base_url).open().login(
    "eleve.test@codeunmax.fr",
    "Test1234!",
  )

  assert dashboard.is_displayed(), "Le tableau de bord n'est pas affiche apres un login valide"
  assert "tableau de bord" in dashboard.title_text().lower(), (
    f"Titre inattendu : {dashboard.title_text()!r}"
  )


@pytest.mark.e2e
@pytest.mark.parametrize(
  "email,password,message_attendu",
  [
    ("eleve@codeunmax.fr", "MauvaisMotDePasse", "mot de passe incorrect"),
    ("inconnu@test.fr", "MotDePasse123", "mot de passe incorrect"),
    ("", "Test1234!", "champs obligatoires"),
    ("eleve@codeunmax.fr", "", "champs obligatoires"),
  ],
  ids=[
    "mauvais_mot_de_passe",
    "utilisateur_inconnu",
    "email_vide",
    "mot_de_passe_vide",
  ],
)
def test_login_refuse_affiche_message_erreur(
  driver,
  base_url,
  email,
  password,
  message_attendu,
):
  login_page = LoginPage(driver, base_url).open().submit_login(email, password)

  assert message_attendu in login_page.error_message().lower(), (
    f"Message d'erreur inattendu : {login_page.error_message()!r}"
  )
