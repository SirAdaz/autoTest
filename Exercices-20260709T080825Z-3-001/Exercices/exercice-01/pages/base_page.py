from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
  DEFAULT_TIMEOUT = 10

  def __init__(self, driver: WebDriver, base_url: str) -> None:
    self.driver = driver
    self.base_url = base_url
    self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

  def open(self, path: str) -> "BasePage":
    self.driver.get(f"{self.base_url}{path}")
    return self

  def type_text(self, locator: tuple[str, str], text: str) -> None:
    element = self.wait.until(EC.visibility_of_element_located(locator))
    element.clear()
    element.send_keys(text)

  def click(self, locator: tuple[str, str]) -> None:
    element = self.wait.until(EC.element_to_be_clickable(locator))
    element.click()

  def get_text(self, locator: tuple[str, str]) -> str:
    element = self.wait.until(EC.visibility_of_element_located(locator))
    return element.text

  def is_present(self, locator: tuple[str, str]) -> bool:
    try:
      self.wait.until(EC.presence_of_element_located(locator))
      return True
    except Exception:
      return False

  def find_elements(self, locator: tuple[str, str]) -> list[WebElement]:
    self.wait.until(EC.presence_of_element_located(locator))
    return self.driver.find_elements(*locator)
