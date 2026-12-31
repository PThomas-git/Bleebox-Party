<img src="logo.svg" width="120" alt="">

# Bleebox Party

Un jeu de soirée façon Jackbox, en français, pour adultes. Un PC affiche le jeu, chacun joue sur son téléphone en scannant le QR code. De 3 à 10 joueurs, sur le même Wi-Fi.

## Installer (Linux)

Il faut `git` et `python3` (3.8 ou plus), rien d'autre.

```bash
git clone https://github.com/PThomas-git/Bleebox-Party.git
bash Bleebox-Party/lancer.sh
```

Relance `lancer.sh` à chaque soirée : il récupère la dernière version tout seul. Sous Windows, double-clique sur `lancer.bat`.

Si les téléphones ne trouvent pas le PC : `sudo ufw allow 8000/tcp`, ou `bash lancer.sh --ip ADRESSE` si l'adresse du QR code est fausse.

## Les jeux

- **11 manches** : Le Bluff, Qui de nous, Dessin pourri, Je n'ai jamais, Punchlines, L'Imposteur, Les Enchères de la honte, Red Flag, Le Tribunal, Qui a écrit ça ?, Téléphone dessiné
- **10 mini-jeux** : Fais sauter le bouchon, Réflexe, Patate chaude, Chrono aveugle, Le Traître, Tu préfères, Bosnie ou pas Bosnie, Le Sniper, Course de Blees, Le Bouton interdit

## Les cartes

Le bouton **Cartes** permet de couper un thème, d'éteindre une carte, et de créer, importer ou exporter des packs. Un pack est un fichier texte :

```
[Gages]
Appelle {A} « mon roi » jusqu'à minuit.

[Tu préfères]
Perdre ton téléphone = Perdre ton permis

[Punchlines]
Le pire tatouage de {A} : ___
```

`{A}` devient le prénom d'un joueur au hasard. Tes packs vivent dans `cartes/`, un dossier que les mises à jour ne touchent jamais.

## Mode test

Le bouton **Mode test** lance n'importe quel jeu avec trois Bleebots. La télé et ton téléphone sont côte à côte dans la même page.

Touches de l'écran : Espace passe, P met en pause, M coupe la musique, S coupe les bruitages.
