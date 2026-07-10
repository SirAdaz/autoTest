from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
  PATH = "/login"
  EMAIL = (By.ID, "email")
  PASSWORD = (By.ID, "password")
  SUBMIT = (By.ID, "submit")
  ERROR = (By.CSS_SELECTOR, ".alert-error")

  def open(self) -> LoginPage:
    super().open(self.PATH)
    return self

  def login(self, email: str, password: str) -> DashboardPage:
    from pages.dashboard_page import DashboardPage

    self.type_text(self.EMAIL, email)
    self.type_text(self.PASSWORD, password)
    self.click(self.SUBMIT)
    return DashboardPage(self.driver, self.base_url)

  def submit_login(self, email: str, password: str) -> LoginPage:
    self.type_text(self.EMAIL, email)
    self.type_text(self.PASSWORD, password)
    self.click(self.SUBMIT)
    return self

  def error_message(self) -> str:
    return self.get_text(self.ERROR)

  def is_formulaire_visible(self) -> bool:
    return (
      self.is_present(self.EMAIL)
      and self.is_present(self.PASSWORD)
      and self.is_present(self.SUBMIT)
    )
