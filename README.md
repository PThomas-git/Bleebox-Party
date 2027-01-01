<img src="logo.svg" width="120" alt="">

# Bleebox Party

Un jeu de soirée façon Jackbox, en français, pour adultes. Un PC affiche le jeu, chacun joue sur son téléphone en scannant le QR code. De 3 à 10 joueurs, sur le même Wi-Fi.

## Installer

Il faut `git` et Python 3.8 ou plus, rien d'autre. C'est pareil sous Windows et Linux :

```
git clone https://github.com/PThomas-git/Bleebox-Party.git
```

Ensuite, à chaque soirée :

- **Windows** : double-clique sur `lancer.bat`. La première fois, accepte l'autorisation réseau que Windows demande.
- **Linux** : `bash Bleebox-Party/lancer.sh`

Le lanceur récupère la dernière version tout seul, puis ouvre l'écran du jeu. Sans internet, il lance la version déjà là.

Pour fermer le jeu : le bouton **Quitter** du salon ou du menu, ou Ctrl+C dans le terminal. Sans écran ni téléphone ouvert, il se ferme tout seul au bout de 15 minutes. Si tu le relances alors qu'il tourne déjà, il rouvre simplement l'écran.

Si les téléphones ne trouvent pas le PC :

- mauvaise adresse sous le QR code : ajoute `--ip ADRESSE` au lancement ;
- Linux : `sudo ufw allow 8000/tcp` ;
- Windows : autorise Python pour les réseaux privés et publics dans « Autoriser une application via le Pare-feu Windows ».

## Les jeux

- **11 manches** : Le Bluff, Qui de nous, Dessin pourri, Je n'ai jamais, Punchlines, L'Imposteur, Les Enchères de la honte, Red Flag, Le Tribunal, Qui a écrit ça ?, Téléphone dessiné
- **10 mini-jeux** : Fais sauter le bouchon, Réflexe, Patate chaude, Chrono aveugle, Le Traître, Tu préfères, Bosnie ou pas Bosnie, Le Sniper, Course de Blees, Le Bouton interdit

## Pendant la partie

- **Menu** (bouton à trois barres ou touche P) : ajouter ou enlever des manches, couper les gages ou l'alcool, sauter un jeu, retirer un joueur endormi, finir tout de suite et voir le podium.
- **Mi-temps** : dès 4 manches, le groupe vote pour raccourcir, allonger ou finir.
- **Séries** : gagne deux jeux de suite (le plus de points sur le jeu) et tes gains du suivant comptent ×1,5. Trois de suite ou plus : ×2. Si la moitié du groupe ou plus finit ex æquo, les séries ne bougent pas. Les gages et les prédictions ne comptent pas.
- **Le Tribunal** : l'avocat parle sans limite de temps, sauf si tous les autres touchent « J'en ai assez entendu ». L'accusé et l'avocat ne votent pas.
- **Gages** : pendant un gage trop dur, les autres peuvent voter depuis leur téléphone pour en changer (plus de la moitié d'entre eux, deux fois au maximum). quand quelqu'un dit « C'est fait ! », les autres votent. Validé : +100. Se dégonfler coûte un quart de ses points, entre 100 et 300 (le prix est écrit sur le bouton). Raté : la moitié de ce prix.
- **Blees** : dans le salon, chacun choisit chapeau, visage et couleur sur son téléphone.

## Les cartes

Le bouton **Cartes** ouvre les profils. « Par défaut », c'est le jeu tel quel. Un profil à toi garde tes cartes et tout ce que tu as coupé : thèmes, jeux, cartes une par une. Il s'exporte et s'importe en un fichier texte :

```
[Gages]
Appelle {A} « mon roi » jusqu'à minuit.

[Tu préfères]
Perdre ton téléphone = Perdre ton permis

[Punchlines]
Le pire tatouage de {A} : ___

[Sans : thèmes]
Alcool

[Sans : Qui de nous]
serait le pire parent ?
```

Chaque carte affiche son thème. Quand tu coupes un thème ou toutes les cartes d'un jeu, tu peux rallumer celles que tu veux garder : elles vont dans une partie `[Avec : Qui de nous]`.

`{A}` devient le prénom d'un joueur au hasard. Les cartes envoyées depuis les téléphones s'ajoutent à tous les profils. Tes profils vivent dans `cartes/`, un dossier que les mises à jour ne touchent jamais.

## Mode test

Le bouton **Mode test** lance n'importe quel jeu avec trois Bleebots. La télé et ton téléphone sont côte à côte dans la même page.

Touches de l'écran : Espace passe, P ouvre le menu, F met en plein écran, M coupe la musique, S coupe les bruitages.
