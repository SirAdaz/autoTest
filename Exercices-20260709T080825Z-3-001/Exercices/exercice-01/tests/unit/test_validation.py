import pytest

from app.validation import email_valide


@pytest.mark.unit
def test_email_valide_accepte_adresse_correcte():
    assert email_valide("eleve@codeunmax.fr") is True


@pytest.mark.unit
def test_email_valide_rejette_adresse_invalide():
    assert email_valide("pas-un-email") is False
