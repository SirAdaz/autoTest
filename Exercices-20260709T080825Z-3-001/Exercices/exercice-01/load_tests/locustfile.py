import os

from locust import HttpUser, between, task


class UtilisateurConnexion(HttpUser):
  """Simule 10 apprenants qui consultent et soumettent le formulaire de login."""

  wait_time = between(1, 2)

  def on_start(self) -> None:
    self.email = os.getenv("TEST_USER_EMAIL", "eleve.test@codeunmax.fr")
    self.password = os.getenv("TEST_USER_PASSWORD", "Test1234!")

  @task(1)
  def consulter_page_login(self) -> None:
    self.client.get("/login", name="GET /login")

  @task(3)
  def soumettre_login(self) -> None:
    self.client.post(
      "/login",
      data={"email": self.email, "password": self.password},
      name="POST /login",
    )
