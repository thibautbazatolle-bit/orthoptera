# Orthoptera

Outil pour apprendre et réviser les chants d'orthoptères (criquets, grillons, sauterelles) des Hauts-de-France, à partir des enregistrements de [xeno-canto](https://xeno-canto.org/).

Ouvrir `index.html` dans un navigateur pour lancer l'outil.

## Application Android

Le dossier `android/` contient une petite appli qui embarque `index.html`. GitHub la compile et la signe automatiquement à chaque modification (onglet **Actions**), puis la publie dans **Releases**.

Télécharger la dernière version : https://github.com/thibautbazatolle-bit/orthoptera/releases/latest/download/chants-orthopteres.apk

Sécurité : l'appli ne demande que l'accès à internet (pour les sons de xeno-canto), n'affiche que ses propres pages, ouvre les liens externes dans le navigateur, et n'utilise que des connexions chiffrées. La clé de signature est stockée dans les secrets du dépôt, jamais dans le code.
