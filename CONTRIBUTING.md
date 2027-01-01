# Contribuer

## Sans compte GitHub

Écrivez à contact@pando-studio.com. Dites de quelle règle, de quel outil ou de quelle ressource vous parlez. Nous reportons votre remarque ici, sans votre nom sauf si vous le demandez.

## Avec GitHub

1. Ouvrez un ticket et choisissez un modèle : remarque sur une règle, ressource, outil.
2. Pour changer un texte, ouvrez le fichier, cliquez sur le crayon et proposez votre version. Expliquez en une phrase pourquoi.
3. Une personne relit et répond. Un refus est toujours expliqué.

## Ce que nous demandons

- **Pas de situation personnelle, pas de nom d'entreprise ni de collègue.** Tout est public, et l'historique reste même après suppression. Un accord d'entreprise déjà public peut être cité avec son lien.
- **Des textes que vous avez le droit de partager.** Ne copiez pas une charte interne sans accord écrit. Indiquez la source et sa licence si vous reprenez un texte.
- **Une règle courte :** 60 mots au plus, avec des [crochets] à remplir. Dites aussi ce qu'elle ne règle pas.
- **Un fait, une source ouverte et lue.** Sinon, écrivez « à vérifier ».
- **L'IA est permise, mais dites-le.** La personne qui propose a relu et répond de son texte.

En proposant un texte ou du code, vous acceptez la licence du dossier (voir [LICENCES.md](LICENCES.md)). Pour une règle, c'est CC0 : ce choix ne peut pas être annulé.

## Modifier le site

Python 3.9 ou plus récent, rien à installer.

```sh
python3 controles/verifier.py
python3 site/build.py
python3 -m http.server 8000 --directory site/dist
```
