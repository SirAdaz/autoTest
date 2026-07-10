# Tests non fonctionnels — quand les utiliser ?

Ce document accompagne le bonus de l'exercice 04 (Locust + OWASP ZAP).

## Tests de charge (Locust)

**Pertinents quand :**

- on valide la tenue d'un parcours critique sous charge (ici : `/login`)
- on prepare une montee en charge prevue (rentree, examen, lancement de cours)
- on compare l'impact d'une optimisation (cache, pool DB, scaling)

**Moins pertinents quand :**

- la logique metier change encore souvent (les regressions fonctionnelles passent d'abord par pytest)
- l'environnement de test n'est pas representatif de la production

**Demo du projet :** 10 utilisateurs simules sur `GET /login` et `POST /login`.

## Audit securite (OWASP ZAP baseline)

**Pertinent quand :**

- une version est candidate au deploiement (staging / pre-prod)
- on veut detecter rapidement des failles communes (headers manquants, XSS reflechi, etc.)
- on complete les tests fonctionnels par une passe automatisee non intrusive

**Limites :**

- le mode baseline ne remplace pas un pentest manuel
- une demo Flask locale n'a pas la meme surface d'attaque qu'un deploiement reel (HTTPS, reverse proxy, cookies secure)

**Demo du projet :** scan passif de `http://localhost:8000` avec rapport HTML genere.

## Complementarite avec la suite pytest

| Type | Outil | Role |
|---|---|---|
| Fonctionnel unitaire | pytest | regles metier, mocks |
| Fonctionnel E2E | pytest + Selenium | parcours utilisateur |
| Charge | Locust | comportement sous concurrence |
| Securite | OWASP ZAP | vulnerabilites web courantes |

Les quatre couches se completent : pytest prouve que ca marche, Locust que ca tient la charge, ZAP qu'il n'y a pas de signal d'alerte evident cote securite.
