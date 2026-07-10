# language: fr
Fonctionnalité: Connexion à la plateforme
  En tant qu'apprenant
  Je veux me connecter avec des identifiants valides
  Afin d'accéder à mon tableau de bord

  @e2e
  Scénario: Connexion réussie avec des identifiants valides
    Étant donné que je suis sur la page de connexion
    Quand je me connecte avec l'email "eleve.test@codeunmax.fr" et le mot de passe "Test1234!"
    Alors je vois mon tableau de bord
