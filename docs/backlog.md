# Backlog

## US-01 · Créer mon profil (à faire)
En tant que candidat, je veux renseigner mon métier visé et mes compétences, afin de recevoir des offres qui me correspondent.
- C1 · Étant donné un candidat connecté sans profil, quand il enregistre « Développeur Python » et trois compétences, alors son profil est créé et réaffiché tel quel.
- C2 · Étant donné un profil sans métier visé, quand le candidat l'enregistre, alors l'API répond 422 et rien n'est enregistré.
- C3 · Étant donné deux candidats, quand l'un demande le profil de l'autre, alors l'API répond 404.

## US-02 · Voir les offres de mon métier (à faire)
En tant que candidat, je veux voir les offres de mon métier visé, afin de choisir où postuler.
- C1 · Étant donné 5 offres dont 2 pour « Développeur Python », quand Camille (métier visé : Développeur Python) ouvre la liste, alors elle voit exactement ces 2 offres, la plus récente en premier.
- C2 · Étant donné aucune offre pour son métier, quand elle ouvre la liste, alors elle voit « Aucune offre pour l'instant », pas une erreur.

## US-04 · Valider et envoyer une candidature (à faire)
En tant que candidat, je veux envoyer une candidature que j'ai validée, afin de postuler sans risque d'envoi en double.
- C1 · Étant donné un brouillon validé pour l'offre 42, quand Camille clique sur Envoyer, alors un seul mail arrive dans Mailpit et la candidature passe au statut « envoyée ».
- C2 · Étant donné une candidature déjà envoyée pour l'offre 42, quand Camille clique à nouveau sur Envoyer, alors l'API répond 409 et aucun mail n'est envoyé.
- C3 · Étant donné un brouillon non validé, quand on appelle l'envoi, alors l'API répond 409 et aucun mail n'est envoyé.

## Plus tard
- US-03 · Générer un brouillon de lettre avec l'IA locale (à caler avec le cours « Intégrer un LLM »).
- US-05 · Suivre mes candidatures et leurs statuts.
- US-06 · Exporter et supprimer toutes mes données (RGPD).
- US-07 · Profil vectorisé et suggestions d'offres (RAG), en option.
