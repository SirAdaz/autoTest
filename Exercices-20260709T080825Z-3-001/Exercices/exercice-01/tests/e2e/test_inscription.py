import pytest

from pages.inscription_page import InscriptionPage


@pytest.mark.e2e
@pytest.mark.flaky(reruns=2)
def test_inscription_formulaire_affiche_confirmation(session_connectee, apprenant):
  inscription = (
    session_connectee.ouvrir_catalogue()
    .s_inscrire_au_premier_cours()
    .s_inscrire(apprenant["nom"], "Je souhaite suivre ce cours.")
  )

  message = inscription.message_confirmation().lower()
  assert "inscription" in message, f"Message de confirmation inattendu : {message!r}"


@pytest.mark.e2e
def test_inscription_directe_au_cours_python_avance(driver, base_url, apprenant):
  inscription = (
    InscriptionPage(driver, base_url)
    .open_for_course("python-avance")
    .s_inscrire(apprenant["nom"])
  )

  message = inscription.message_confirmation().lower()
  assert "confirmee" in message, f"Message de confirmation inattendu : {message!r}"
