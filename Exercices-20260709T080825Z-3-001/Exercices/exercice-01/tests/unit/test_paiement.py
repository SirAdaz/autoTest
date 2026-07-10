import pytest
import responses

from app.inscription import inscrire_cours_payant


@pytest.mark.unit
@responses.activate
def test_inscription_payante_acceptee(payment_api_url):
  responses.add(
    responses.POST,
    payment_api_url,
    json={"status": "ok"},
    status=200,
  )

  resultat = inscrire_cours_payant(
    "http://localhost:8000",
    payment_api_url,
    {"email": "eleve.test@codeunmax.fr"},
    "python-avance",
  )

  assert resultat["ok"] is True, f"Resultat inattendu : {resultat!r}"
  assert "confirmee" in resultat["message"].lower()


@pytest.mark.unit
@responses.activate
def test_inscription_payante_refusee_affiche_erreur(payment_api_url):
  responses.add(responses.POST, payment_api_url, status=402)

  resultat = inscrire_cours_payant(
    "http://localhost:8000",
    payment_api_url,
    {"email": "eleve.test@codeunmax.fr"},
    "python-avance",
  )

  assert resultat["ok"] is False, f"Le paiement refuse aurait du echouer : {resultat!r}"
  assert "refuse" in resultat["message"].lower()
