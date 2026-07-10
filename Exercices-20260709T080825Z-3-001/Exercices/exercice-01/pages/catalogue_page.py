from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CataloguePage(BasePage):
  PATH = "/catalogue"
  COURSE_CARD = (By.CSS_SELECTOR, ".cours-card")
  COURSE_TITLE = (By.CSS_SELECTOR, ".cours-titre")
  INSCRIBE_LINK = (By.LINK_TEXT, "S inscrire")

  def open(self) -> CataloguePage:
    super().open(self.PATH)
    return self

  def nombre_cours(self) -> int:
    return len(self.find_elements(self.COURSE_CARD))

  def premier_titre_cours(self) -> str:
    card = self.find_elements(self.COURSE_CARD)[0]
    return card.find_element(*self.COURSE_TITLE).text.strip()

  def titres_cours(self) -> list[str]:
    return [
      carte.find_element(*self.COURSE_TITLE).text.strip()
      for carte in self.find_elements(self.COURSE_CARD)
    ]

  def s_inscrire_au_premier_cours(self) -> InscriptionPage:
    from pages.inscription_page import InscriptionPage

    card = self.find_elements(self.COURSE_CARD)[0]
    card.find_element(*self.INSCRIBE_LINK).click()
    return InscriptionPage(self.driver, self.base_url)
