from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InscriptionPage(BasePage):
  NOM = (By.ID, "nom")
  MOTIVATION = (By.ID, "motivation")
  SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
  SUCCESS = (By.CSS_SELECTOR, ".alert-success")

  def open_for_course(self, cours_id: str) -> "InscriptionPage":
    super().open(f"/cours/{cours_id}/inscription")
    return self

  def s_inscrire(self, nom: str, motivation: str = "Motivation test") -> "InscriptionPage":
    self.type_text(self.NOM, nom)
    self.type_text(self.MOTIVATION, motivation)
    self.click(self.SUBMIT)
    return self

  def message_confirmation(self) -> str:
    return self.get_text(self.SUCCESS)
