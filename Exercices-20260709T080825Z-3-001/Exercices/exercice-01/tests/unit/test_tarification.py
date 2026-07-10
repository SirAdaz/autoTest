import pytest

from app.tarification import prix_inscription


@pytest.mark.unit
@pytest.mark.parametrize(
  "nb_cours,prix_attendu",
  [
    (1, 40.0),
    (2, 80.0),
    (3, 102.0),
    (4, 136.0),
  ],
  ids=[
    "un_cours",
    "deux_cours",
    "trois_cours_avec_remise",
    "quatre_cours_avec_remise",
  ],
)
def test_prix_inscription_applique_remise_fidelite_des_le_troisieme_cours(
  nb_cours: int,
  prix_attendu: float,
) -> None:
  assert prix_inscription(nb_cours) == prix_attendu, (
    f"Prix inattendu pour {nb_cours} cours : {prix_inscription(nb_cours)!r}"
  )
