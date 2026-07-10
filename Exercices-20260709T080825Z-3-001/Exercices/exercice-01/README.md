# Code un max — Suite de tests MSPR (exercices 01 à 04)

[![CI](https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/ci.yml)

> Remplace `OWNER/REPO` par l'URL de ton depot GitHub pour activer le badge.

## Prerequis

- Python 3.11+
- Google Chrome et Mozilla Firefox installes
- Git

## Cloner et installer

```powershell
git clone <url-du-depot>
cd Exercices-20260709T080825Z-3-001/Exercices/exercice-01

python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt

copy .env.example .env
```

## Lancer l'application (tests E2E)

```powershell
.venv\Scripts\python.exe -m app.server
```

L'application ecoute sur http://localhost:8000.

## Lancer les tests

Depuis `exercice-01` :

```powershell
# Suite complete (sequentiel)
.venv\Scripts\python.exe -m pytest -v

# Suite complete en parallele
.venv\Scripts\python.exe -m pytest -n auto -v

# Unitaires uniquement
.venv\Scripts\python.exe -m pytest -m unit -v

# E2E cross-browser (Chrome + Firefox)
.venv\Scripts\python.exe -m pytest -m e2e -v

# Rapport HTML + couverture (commande MSPR)
.venv\Scripts\python.exe -m pytest -n auto --cov=app --cov-report=html:reports/coverage --cov-report=term-missing --html=reports/report.html --self-contained-html
```

Ouvrir `reports/report.html` pour le rapport de tests et `reports/coverage/index.html` pour la couverture.

## Structure du projet

```
app/                    # application Flask de demo
pages/                  # Page Objects Selenium
tests/
  unit/                 # validation, tarification (TDD), mock paiement
  e2e/                  # parcours navigateur (Chrome + Firefox)
  conftest.py           # config, Faker, fixture apprenant
load_tests/             # demo Locust (bonus exo 04)
security/               # script OWASP ZAP baseline (bonus exo 04)
docs/                   # note tests non fonctionnels
.github/workflows/ci.yml
```

## Variables d'environnement

| Variable | Defaut | Description |
|---|---|---|
| `BASE_URL` | `http://localhost:8000` | URL de la plateforme |
| `TEST_USER_EMAIL` | `eleve.test@codeunmax.fr` | Compte pour `session_connectee` |
| `TEST_USER_PASSWORD` | `Test1234!` | Mot de passe du compte de test |
| `PAYMENT_API_URL` | `https://paiement.codeunmax.fr/charge` | API de paiement mockee |
| `FAKER_SEED` | `42` | Seed Faker pour reproductibilite |
| `HEADLESS` | `true` | Navigateur headless si `true` |

## Exercice 04 — points cles

- **TDD** : `tests/unit/test_tarification.py` (remise 15 % des le 3e cours)
- **Cross-browser** : chaque test E2E s'execute sur Chrome et Firefox (`[chrome]` / `[firefox]` dans le nom) ; le scenario BDD reste sur Chrome
- **Parallelisation** : `pytest -n auto` via pytest-xdist
- **Stabilisation** : attentes explicites (`WebDriverWait` dans `BasePage`) ; rerun documente sur le parcours inscription complet (`@pytest.mark.flaky`)
- **CI** : lint + suite complete parallele + artefacts `report.html` et couverture

## Pipeline CI

Le workflow `.github/workflows/ci.yml` execute :

1. `lint` — ruff
2. `full_suite` — tous les tests en parallele, Chrome + Firefox, rapport HTML et couverture publies en artefacts

## Livrable MSPR

Joindre le dernier `reports/report.html` genere avant la soutenance.

## Bonus — charge et securite (exercice 04)

Voir aussi `docs/tests-non-fonctionnels.md` pour savoir **quand** lancer ces tests.

### Test de charge Locust (10 utilisateurs)

Prerequis : serveur demarre (`python -m app.server`).

```powershell
.venv\Scripts\pip.exe install locust
.venv\Scripts\locust.exe -f load_tests/locustfile.py --headless -u 10 -r 2 -t 30s --host http://localhost:8000
```

- `-u 10` : 10 utilisateurs simules
- `-r 2` : montee progressive (2 users/s)
- `-t 30s` : duree de la campagne

Interface web (optionnel) : `locust -f load_tests/locustfile.py --host http://localhost:8000` puis http://localhost:8089

### OWASP ZAP baseline

Prerequis : [Docker](https://www.docker.com/) installe, serveur demarre.

```powershell
powershell -ExecutionPolicy Bypass -File security/run-zap-baseline.ps1
```

Sous Linux/macOS :

```bash
bash security/run-zap-baseline.sh http://host.docker.internal:8000
```

Le rapport est genere dans `reports/zap-baseline.html`.
