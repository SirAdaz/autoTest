import pytest

from pages.catalogue_page import CataloguePage


@pytest.mark.e2e
def test_catalogue_affiche_au_moins_un_cours(session_connectee, base_url):
  catalogue = session_connectee.ouvrir_catalogue()

  assert catalogue.nombre_cours() >= 1, (
    f"Nombre de cours inattendu : {catalogue.nombre_cours()}"
  )
  assert catalogue.premier_titre_cours() != "", "Le premier cours n'a pas de titre"


@pytest.mark.e2e
def test_catalogue_contient_cours_python_avance(driver, base_url):
  catalogue = CataloguePage(driver, base_url).open()

  assert "Python avance" in catalogue.titres_cours(), (
    f"Cours attendu absent, titres trouves : {catalogue.titres_cours()!r}"
  )
