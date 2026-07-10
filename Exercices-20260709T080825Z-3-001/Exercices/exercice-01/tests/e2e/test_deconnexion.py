import pytest


@pytest.mark.e2e
def test_deconnexion_retourne_a_l_ecran_login(session_connectee):
  login_page = session_connectee.se_deconnecter()

  assert login_page.is_formulaire_visible(), (
    "Le formulaire de connexion n'est pas visible apres deconnexion"
  )
