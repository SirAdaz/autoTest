import os

import requests


def inscrire_cours_payant(base_url, payment_api, apprenant, cours_id):
    """Inscrit un apprenant a un cours payant via l'API de paiement externe."""
    paiement = requests.post(
        payment_api,
        json={
            "email": apprenant["email"],
            "cours": cours_id,
            "montant": 4000,
        },
        timeout=10,
    )
    if paiement.status_code == 402:
        return {"ok": False, "message": "Paiement refuse, verifiez votre carte"}
    paiement.raise_for_status()
    return {"ok": True, "message": "Inscription confirmee"}


def supprimer_compte(email: str, base_url: str | None = None) -> None:
    """Supprime un compte de test via l'API de la plateforme."""
    api_base = base_url or os.getenv("BASE_URL", "http://localhost:8000")
    try:
        response = requests.delete(
            f"{api_base}/api/users",
            params={"email": email},
            timeout=2,
        )
        response.raise_for_status()
    except requests.RequestException:
        pass


def creer_compte(email: str, password: str, base_url: str | None = None) -> None:
    """Cree un compte de test via l'API de la plateforme."""
    api_base = base_url or os.getenv("BASE_URL", "http://localhost:8000")
    response = requests.post(
        f"{api_base}/api/users",
        json={"email": email, "password": password},
        timeout=2,
    )
    response.raise_for_status()
