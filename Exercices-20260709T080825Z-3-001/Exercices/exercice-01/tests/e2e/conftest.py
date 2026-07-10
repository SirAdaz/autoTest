import os
import shutil

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

SUPPORTED_BROWSERS = ["chrome"]
if shutil.which("firefox") or os.getenv("CI"):
  SUPPORTED_BROWSERS.append("firefox")


def _headless_enabled() -> bool:
  return os.getenv("HEADLESS", "true").lower() in ("1", "true", "yes")


def _create_driver(browser_name: str) -> webdriver.Remote:
  if browser_name == "chrome":
    options = ChromeOptions()
    if _headless_enabled():
      options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)

  if browser_name == "firefox":
    options = FirefoxOptions()
    if _headless_enabled():
      options.add_argument("-headless")
    return webdriver.Firefox(options=options)

  msg = f"Navigateur non supporte : {browser_name!r}"
  raise ValueError(msg)


@pytest.fixture(params=SUPPORTED_BROWSERS, ids=SUPPORTED_BROWSERS)
def driver(request: pytest.FixtureRequest):
  browser = _create_driver(request.param)
  yield browser
  browser.quit()


@pytest.fixture
def session_connectee(driver, config) -> DashboardPage:
  login_page = LoginPage(driver, config.base_url)
  dashboard = login_page.open().login(
    config.test_user_email,
    config.test_user_password,
  )
  assert dashboard.is_displayed(), "La fixture session_connectee n'a pas pu se connecter"
  return dashboard
