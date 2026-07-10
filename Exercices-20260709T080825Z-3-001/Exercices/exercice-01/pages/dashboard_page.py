from __future__ import annotations

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DashboardPage(BasePage):
  PATH = "/dashboard"
  DASHBOARD = (By.ID, "dashboard")
  TITLE = (By.CSS_SELECTOR, "h1.dashboard-title")
  LOGOUT = (By.ID, "logout")
  CATALOGUE_LINK = (By.LINK_TEXT, "Catalogue")

  def is_displayed(self) -> bool:
    return self.is_present(self.DASHBOARD)

  def title_text(self) -> str:
    return self.get_text(self.TITLE)

  def se_deconnecter(self) -> LoginPage:
    from pages.login_page import LoginPage

    self.click(self.LOGOUT)
    return LoginPage(self.driver, self.base_url)

  def ouvrir_catalogue(self) -> CataloguePage:
    from pages.catalogue_page import CataloguePage

    self.click(self.CATALOGUE_LINK)
    return CataloguePage(self.driver, self.base_url)
