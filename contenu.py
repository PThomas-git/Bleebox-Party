# -*- coding: utf-8 -*-
"""
Tout le texte du jeu est ici : ajoute, change ou supprime des lignes librement.
Garde juste les guillemets et la virgule en fin de ligne, puis relance le jeu.
{A} est remplacé par le prénom d'un joueur au hasard, {ANNEE} par la nouvelle année.
Pour tes cartes à toi, passe plutôt par la page « Cartes » du jeu : les mises à jour n'y touchent pas.
"""

# (question à trou, vraie réponse)
BLUFF = [
    ("L'hymne officiel de la Bosnie-Herzégovine a une particularité : il n'a pas de ___.", "paroles"),
    ("La Bosnie-Herzégovine possède une côte sur l'Adriatique. Elle mesure environ ___.", "20 kilomètres"),
    ("En 1932, l'armée australienne a sorti les mitrailleuses contre ___. Et elle a perdu.", "des émeus"),
    ("En Suisse, la loi interdit de posséder un seul ___, parce qu'il déprimerait.", "cochon d'Inde"),
    ("L'animal national de l'Écosse est ___.", "la licorne"),
    ("Le prix Ig Nobel de biologie 2003 récompense le premier cas documenté de nécrophilie homosexuelle chez ___.", "le canard colvert"),
    ("Le pénis de l'échidné possède ___.", "quatre têtes"),
    ("La hyène tachetée femelle accouche par ___.", "son clitoris"),
    ("Après l'amour, il arrive qu'une limace-banane ___ de sa partenaire.", "ronge le pénis"),
    ("Pour motiver des pandas à se reproduire, des soigneurs chinois leur ont montré ___.", "du porno de pandas"),
    ("John Harvey Kellogg, l'homme des céréales, prônait une alimentation fade pour lutter contre ___.", "la masturbation"),
    ("En 1954, le maire de Châteauneuf-du-Pape a interdit par arrêté ___ sur sa commune.", "l'atterrissage de soucoupes volantes"),
    ("L'élan apprivoisé de l'astronome Tycho Brahe serait mort après avoir ___.", "trop bu de bière"),
    ("Jusqu'en 2020, un village autrichien s'appelait ___. Il a changé de nom.", "Fucking"),
    ("À Londres, en 1814, une vague géante de ___ a tué huit personnes.", "bière"),
    ("À Falaise, en 1386, on a jugé puis exécuté en public ___.", "une truie"),
    ("On raconte que le perroquet du président Andrew Jackson a été viré de son enterrement parce qu'il ___.", "disait trop de gros mots"),
    ("Pendant des années, le maire honoraire de Talkeetna, en Alaska, était ___.", "un chat"),
    ("Des chercheurs japonais ont appris à des pigeons à distinguer un Picasso d'un ___.", "Monet"),
    ("Pour économiser les obus à l'entraînement, la Royal Navy a demandé à ses marins de ___.", "crier « Bang ! »"),
    ("L'ambre gris, longtemps utilisé dans les parfums de luxe, vient ___.", "de l'intestin du cachalot"),
    ("À Reykjavik, en Islande, un musée entier est consacré ___.", "aux pénis"),
    ("Avant la gomme en caoutchouc, on effaçait le crayon avec ___.", "de la mie de pain"),
    ("Dans les années 1830, un médecin américain vendait le ketchup comme ___.", "un médicament"),
    ("L'hippopotame marque son territoire en utilisant sa queue pour ___.", "projeter sa merde partout"),
    ("Selon une anecdote célèbre, Napoléon a dû fuir une attaque de ___.", "lapins"),
    ("Les wombats sont connus pour leurs crottes en forme de ___.", "cube"),
]

# Vote : « Qui de nous… »
QUI = [
    "finira {ANNEE} en garde à vue ?",
    "a l'historique de navigation le plus inavouable ?",
    "enverra un message à son ex avant demain matin ?",
    "coucherait avec quelqu'un juste pour son appart ?",
    "ferait la pire star de film X ?",
    "simule le mieux ?",
    "a déjà envoyé un nude à la mauvaise personne ?",
    "tiendrait le moins longtemps dans un couvent ?",
    "ouvrirait un OnlyFans et gagnerait 4 € ?",
    "ferait un excellent gourou de secte ?",
    "vendrait les autres pour 500 € ?",
    "survivrait le moins longtemps en prison ?",
    "a le diplôme qui servira le moins ?",
    "finira chez ses parents à 35 ans ?",
    "se ferait larguer par ChatGPT ?",
    "partirait en Bosnie-Herzégovine sur un coup de tête et n'en reviendrait jamais ?",
    "est incapable de placer la Bosnie-Herzégovine sur une carte ?",
    "s'engueulerait trois heures avec un inconnu devant une table « Prove me wrong » ?",
    "rate sa vie avec le plus de panache ?",
    "ment le plus sur son nombre de conquêtes ?",
    "a déjà fait semblant de dormir pour éviter un plan cul ?",
    "vomira en premier ce soir ?",
    "serait le pire parent ?",
    "se marierait à Las Vegas avec quelqu'un rencontré la veille ?",
    "a le fétiche le plus chelou, et on le sait tous ?",
    "ferait pleurer un jury de Master ?",
    "pèterait au lit dès le premier soir ?",
    "deviendrait insupportable avec un million d'euros ?",
    "a le pire goût en matière de mecs, de meufs ou de tout le reste ?",
    "mentirait à la police pour couvrir le groupe ?",
]

# Vote anonyme : « Je n'ai jamais… »
JAMAIS = [
    "couché avec quelqu'un dont j'avais oublié le prénom",
    "envoyé un nude",
    "stalké l'ex de mon ex",
    "fait semblant de jouir",
    "couché dans un lieu public",
    "embrassé quelqu'un présent dans cette pièce",
    "eu un crush sur quelqu'un présent dans cette pièce",
    "fait pipi sous la douche chez quelqu'un d'autre",
    "utilisé un sextoy",
    "ghosté quelqu'un après avoir couché avec",
    "eu un plan à trois",
    "fait un rêve érotique sur un prof",
    "fouillé dans le téléphone de quelqu'un",
    "couché avec quelqu'un en pensant à quelqu'un d'autre",
    "triché à un examen",
    "volé dans un magasin",
    "pleuré après un message vu et ignoré",
    "été interrompu·e en plein acte",
    "menti sur mon nombre de partenaires",
    "critiqué quelqu'un de cette pièce cette semaine",
    "vomi chez quelqu'un sans le dire",
    "eu un faible pour un personnage de dessin animé",
    "envoyé un message coquin au mauvais destinataire",
    "remis un slip ou une culotte sale faute de mieux",
]

# À dessiner. Les autres devront inventer un faux titre.
DESSINS = [
    "Un plan cul qui tourne en réunion Tupperware",
    "La Bosnie-Herzégovine gagne l'Eurovision",
    "Un pigeon en pleine crise existentielle",
    "Le premier rencard de deux huissiers",
    "Un gynécologue qui a peur du noir",
    "Le Père Noël en garde à vue",
    "Une licorne qui regrette son ex",
    "Un strip-teaseur allergique aux paillettes",
    "La gueule de bois de Jésus",
    "Un naturiste dans un champ de cactus",
    "Mamie découvre Tinder",
    "Un fantôme qui mate sous la douche",
    "Un enterrement avec château gonflable",
    "Une orgie de patates",
    "Un débat télé entre deux chèvres",
    "Un kebab qui passe son permis",
    "Dracula chez le dentiste",
    "Un étudiant le 28 du mois",
    "Un exorcisme sur un grille-pain",
    "La fin du monde vue par un caniche",
]

PUNCHLINES = [
    "Le pire truc à dire juste après l'amour : ___",
    "Le pire truc à dire juste avant l'amour : ___",
    "La pire phrase à graver sur ta tombe : ___",
    "La pire phrase d'accroche sur Tinder : ___",
    "Le slogan honnête de l'office du tourisme de Bosnie-Herzégovine : ___",
    "Tu installes une table « Prove me wrong » à la fac. Ton affirmation : ___",
    "Le titre du film X inspiré de la vie de {A} : ___",
    "La vraie raison pour laquelle {A} est célibataire, ou devrait l'être : ___",
    "Le nom de la secte fondée par {A} : ___",
    "Ce que {A} hurle en jouissant : ___",
    "Le motif d'arrestation de {A} en {ANNEE} : ___",
    "Ce que le psy de {A} note dans son carnet : ___",
    "L'avis Google une étoile laissé sur {A} : ___",
    "Le pire cadeau à offrir à un enterrement : ___",
    "Le pire moment pour avoir une érection : ___",
    "Une règle qu'on ne devrait jamais avoir à rappeler dans une partouze : ___",
    "La dernière phrase entendue avant de finir aux urgences : ___",
    "Le nouveau parfum de capotes qui fait un bide : ___",
    "La pire chose à entendre d'un chirurgien pendant l'opération : ___",
    "Comment expliquer ça à ta grand-mère : ___",
    "Le onzième commandement : ___",
    "La pire bonne résolution pour {ANNEE} : ___",
    "Le vrai débouché professionnel d'une licence de socio : ___",
    "Un nouveau motif valable de rupture : ___",
]

# Thème : mots possibles. L'imposteur ne voit que le thème.
IMPOSTEUR = {
    "Lieux où ça sent le sexe ou la sueur": ["Sauna", "Vestiaire", "Boîte de nuit", "Camping", "Hôtel Formule 1", "Salle de sport"],
    "Trucs dans un tiroir de table de nuit": ["Capote", "Sextoy", "Boules Quies", "Mouchoirs", "Lubrifiant", "Chargeur"],
    "Pays et régions": ["Bosnie-Herzégovine", "Belgique", "Corse", "Suisse", "Texas", "Corée du Nord"],
    "Soirées qui tournent mal": ["Mariage", "Réveillon", "Enterrement de vie de garçon", "Repas de famille", "Karaoké", "Premier rencard"],
    "Vie étudiante": ["Partiel", "Pâtes au beurre", "Coloc", "Stage non payé", "CROUS", "Gueule de bois"],
    "Métiers": ["Gynécologue", "Dictateur", "Prof de sport", "Huissier", "Strip-teaseur", "Curé"],
    "À boire": ["Champagne", "Tequila", "Pastis", "Bière tiède", "Jägerbomb", "Rosé en cubi"],
    "Applis": ["Tinder", "LinkedIn", "OnlyFans", "Doctolib", "Vinted", "Leboncoin"],
}

PREFERES = [
    ("Coucher avec ton ex", "Coucher avec l'ex de ton meilleur pote"),
    ("Que ta mère lise tous tes messages", "Lire tous ceux de ta mère"),
    ("Plus jamais d'alcool", "Plus jamais de sexe oral"),
    ("Un an seul en Bosnie", "Un an en coloc avec ton ex"),
    ("Roter à chaque orgasme", "Jouir à chaque éternuement"),
    ("Pèter à chaque fou rire", "Rire à chaque enterrement"),
    ("Tes parents t'entendent", "Tu entends tes parents"),
    ("Avoir un téton sur le front", "Avoir un orteil à la place de la langue"),
    ("Ton historique lu à ton mariage", "Tes notes vocales jouées à ton enterrement"),
    ("Sexe génial, conversation nulle", "Conversation géniale, sexe nul"),
    ("Être moche et riche", "Être canon et à découvert"),
    ("Lécher une barre de métro", "Lécher l'aisselle de ton voisin de gauche"),
    ("Un tatouage du visage de {A}", "Que {A} ait un tatouage du tien"),
    ("Partager ton lit avec {A} pendant un an", "Partager ta brosse à dents avec {A} une semaine"),
]

# Gages sans alcool. On peut toujours se dégonfler.
GAGES = [
    "Lis à voix haute ton dernier message envoyé, ton le plus sensuel possible.",
    "Fais une déclaration d'amour à la personne à ta gauche. Trente secondes, sans rire.",
    "Imite quelqu'un du groupe jusqu'à ce qu'on devine qui c'est.",
    "Mime ta position préférée avec une chaise. Dix secondes, on ne juge pas.",
    "Montre la dernière photo de ta galerie. Ou assume le suspense.",
    "Parle avec un accent des Balkans totalement raté jusqu'à la fin de la prochaine manche.",
    "Défends pendant 30 secondes : « La Bosnie-Herzégovine est la vraie capitale mondiale du cool ».",
    "Assieds-toi derrière une table et dis « Prove me wrong ». Le groupe choisit l'opinion débile à défendre.",
    "Fais une danse sexy de vingt secondes. La musique est choisie par les autres.",
    "Raconte ton pire rencard en une minute.",
    "Simule un orgasme façon commentateur sportif.",
    "Laisse le groupe te choisir un surnom. Il est valable toute la soirée.",
    "Fais dix squats en gardant le contact visuel avec quelqu'un.",
    "Le groupe te pose une question. Réponds honnêtement, ou dégonfle-toi.",
    "Note ton dernier crush sur Google : étoiles et commentaire détaillé.",
    "Présente ton nombril comme un agent immobilier.",
    "Dis à chaque personne une chose gentille, puis un truc vraiment moche sur ses chaussures.",
    "Fais ton discours de réception du César du pire coup de l'année.",
]

# Ajoutés aux gages quand l'option alcool est activée.
GAGES_ALCOOL = [
    "Bois 2 gorgées, puis distribues-en 3.",
    "Trinque avec quelqu'un et buvez une gorgée en vous regardant dans les yeux.",
    "Bois 2 gorgées, ou révèle ton dernier crush.",
    "Tu es barman ou barmaid : sers la prochaine tournée.",
    "Interdit de dire « non » jusqu'à la prochaine manche. Une gorgée à chaque oubli.",
    "Choisis un binôme : jusqu'à la prochaine manche, quand tu bois, il boit.",
]

# Le Tribunal : « X est accusé·e… »
CHARGES = [
    "d'avoir vendu la Bosnie-Herzégovine sur Leboncoin",
    "d'avoir simulé un orgasme pendant un appel Zoom",
    "d'avoir couché avec un sosie de son propre cousin",
    "d'avoir mangé le dernier kebab de quelqu'un en deuil",
    "d'avoir pété dans un ascenseur et accusé un enfant",
    "d'avoir liké une photo de 2014 à 3 h du matin",
    "d'avoir fondé une secte pour ne plus payer de loyer",
    "d'avoir remplacé le lubrifiant par du gel hydroalcoolique",
    "d'avoir dragué à un enterrement, et conclu",
    "d'avoir volé le bébé Jésus d'une crèche municipale",
    "d'avoir utilisé la brosse à dents de l'hôte, et pas pour les dents",
    "d'avoir débattu trois heures contre un distributeur de boissons",
    "d'avoir appelé sa prof « maman », puis son mec ou sa meuf aussi",
    "d'avoir gardé ses chaussettes pendant une partouze",
]

# Qui a écrit ça ?
AVEUX = [
    "Le truc le plus con que j'ai fait bourré·e",
    "Mon pire moment au lit",
    "Un truc que personne ici ne sait sur moi",
    "La chose la plus illégale que j'ai faite",
    "Le pire mensonge que j'ai raconté pour coucher",
    "Mon crush le plus honteux",
    "La dernière fois que j'ai eu vraiment honte",
    "Ce que je fais quand je suis seul·e chez moi",
    "Un truc que je pense de quelqu'un ici, sans dire qui",
]

# Red Flag : secours si un joueur n'écrit rien.
QUALITES = [
    "Canon, riche, et cuisine divinement", "Fait des massages d'une heure sans rien demander",
    "Possède une villa avec piscine en Croatie", "Rit à toutes tes blagues, même les nulles",
    "A un corps de statue grecque", "T'écoute vraiment quand tu parles",
]
DEFAUTS = [
    "sa mère dort dans la chambre", "appelle son sexe « Slobodan »",
    "parle de son ex pendant l'acte", "collectionne les ongles",
    "vit encore dans la voiture de son père", "fait un compte rendu PowerPoint après chaque rapport",
]

# Bosnie ou pas Bosnie : (nom, en Bosnie-Herzégovine ?, où c'est vraiment)
VILLES = [
    ("Mostar", True, "Bosnie-Herzégovine"), ("Banja Luka", True, "Bosnie-Herzégovine"),
    ("Tuzla", True, "Bosnie-Herzégovine"), ("Zenica", True, "Bosnie-Herzégovine"),
    ("Bihać", True, "Bosnie-Herzégovine"), ("Trebinje", True, "Bosnie-Herzégovine"),
    ("Jajce", True, "Bosnie-Herzégovine"), ("Travnik", True, "Bosnie-Herzégovine"),
    ("Neum", True, "Bosnie-Herzégovine"), ("Livno", True, "Bosnie-Herzégovine"),
    ("Doboj", True, "Bosnie-Herzégovine"), ("Konjic", True, "Bosnie-Herzégovine"),
    ("Bugojno", True, "Bosnie-Herzégovine"), ("Čapljina", True, "Bosnie-Herzégovine"),
    ("Stolac", True, "Bosnie-Herzégovine"), ("Brčko", True, "Bosnie-Herzégovine"),
    ("Cazin", True, "Bosnie-Herzégovine"), ("Gradačac", True, "Bosnie-Herzégovine"),
    ("Split", False, "Croatie"), ("Zadar", False, "Croatie"), ("Šibenik", False, "Croatie"),
    ("Osijek", False, "Croatie"), ("Karlovac", False, "Croatie"), ("Knin", False, "Croatie"),
    ("Sisak", False, "Croatie"), ("Slavonski Brod", False, "Croatie"),
    ("Novi Sad", False, "Serbie"), ("Niš", False, "Serbie"), ("Kragujevac", False, "Serbie"),
    ("Subotica", False, "Serbie"), ("Čačak", False, "Serbie"),
    ("Nikšić", False, "Monténégro"), ("Kotor", False, "Monténégro"), ("Budva", False, "Monténégro"),
    ("Maribor", False, "Slovénie"), ("Kranj", False, "Slovénie"), ("Celje", False, "Slovénie"),
    ("Bitola", False, "Macédoine du Nord"), ("Ohrid", False, "Macédoine du Nord"),
    ("Prizren", False, "Kosovo"), ("Elbasan", False, "Albanie"),
    ("Kallax", False, "C'est une étagère IKEA"), ("Rakija", False, "C'est de la gnôle"),
    ("Ajvar", False, "C'est de la purée de poivrons"), ("Bergerac", False, "Dordogne"),
]

# Écran de règles avant chaque jeu : 3 étapes maximum, (dessin, texte très court).
# "gage" : qui prend le gage à la fin (affiché seulement si les gages sont activés).
REGLES = {
    "Prédictions": {"etapes": [("crayon", "Prédis l'avenir de la personne affichée"), ("boule", "On lit tout à la fin")]},
    "Le Bluff": {"etapes": [("crayon", "Invente une fausse réponse"), ("loupe", "Trouve la vraie : +200"), ("nez", "Quelqu'un croit ton mensonge : +100")]},
    "Dessin pourri": {"etapes": [("crayon", "Dessine ta phrase secrète"), ("nez", "Invente un faux titre aux dessins des autres"), ("loupe", "Trouve le vrai titre : +200")]},
    "Qui de nous…": {"etapes": [("doigt", "Vote pour quelqu'un"), ("groupe", "Pareil que la majorité : +100")]},
    "Je n'ai jamais": {"etapes": [("diable", "Coupable ou innocent ? Personne ne verra"), ("cartes", "Devine combien sont coupables : +200")]},
    "L'Imposteur": {"etapes": [("loupe", "Tout le monde a le même mot, sauf l'imposteur"), ("mega", "Chacun dit UN mot d'indice à voix haute"), ("doigt", "Votez : c'est qui ?")]},
    "Punchlines": {"etapes": [("crayon", "Complète la phrase"), ("bouche", "Les autres votent pour la plus drôle"), ("points", "+100 par vote")]},
    "Les Enchères de la honte": {"etapes": [("jetons", "Mise sur quelqu'un pour lui refiler le gage"), ("tickets", "2 tickets pour lui, 1 pour toi"), ("roue", "Ça tombe sur toi ? Gage, et mise perdue ×2")]},
    "Red Flag": {"etapes": [("lettre", "Invente un rencard parfait"), ("drapeau", "Sabote celui d'un autre : « mais… »"), ("doigt", "Le célibataire en choisit un : +200")]},
    "Le Tribunal": {"etapes": [("cage", "Un accusé, un avocat"), ("mega", "L'avocat a 45\u00a0secondes pour le défendre"), ("marteau", "Votez la peine")]},
    "Qui a écrit ça ?": {"etapes": [("lettre", "Avoue un truc, sans ton nom"), ("doigt", "Devine qui a écrit quoi : +100")]},
    "Téléphone dessiné": {"etapes": [("crayon", "Écris une phrase débile"), ("boite", "Un autre la dessine, un autre décrit le dessin…"), ("bouche", "On regarde le massacre")]},
    "Fais sauter le bouchon": {"etapes": [("tape", "Tapote l'écran le plus vite possible"), ("chrono", "10 secondes dès ton premier coup")], "gage": "le plus lent"},
    "Réflexe": {"etapes": [("maintenant", "Appuie quand tu lis MAINTENANT"), ("piege", "Un autre mot ? Touche pas")], "gage": "le dernier"},
    "Patate chaude": {"etapes": [("patate", "T'as la bombe ? Vite, touche un nom"), ("boum", "Elle pète chez toi : −100")], "gage": "celui qui explose"},
    "Chrono aveugle": {"etapes": [("tape", "Appuie pour lancer le chrono"), ("chrono", "Compte dans ta tête"), ("stop", "Rappuie à {r}")], "gage": "le plus loin"},
    "Le Traître": {"etapes": [("ange", "Tout le monde partage : +100 chacun"), ("traitre", "Un seul voleur : +400 pour lui"), ("cage", "Plusieurs voleurs : −150 chacun")], "gage": "un voleur, sinon au hasard"},
    "Tu préfères": {"etapes": [("prefere", "Choisis ton camp"), ("groupe", "T'es dans la majorité : +100")], "gage": "quelqu'un de la minorité"},
    "Bosnie ou pas Bosnie": {"etapes": [("bosnie", "Un nom de ville s'affiche"), ("choix", "Bosnie ou pas ? 7\u00a0secondes"), ("points", "Le plus de bonnes réponses gagne")], "gage": "le dernier"},
    "Le Sniper": {"etapes": [("sniper", "Tire sur quelqu'un en secret"), ("boum", "Le plus visé perd 150"), ("gilet", "Gilet : coûte 50, mais renvoie la balle")], "gage": "celui qui tombe"},
    "Course de Blees": {"etapes": [("gd", "Gauche, droite, gauche, droite…"), ("piege", "Deux fois le même : tu trébuches"), ("course", "Premier arrivé gagne")], "gage": "le dernier"},
    "Le Bouton interdit": {"etapes": [("points", "La cagnotte monte"), ("bouton", "Encaisse avant que ça pète"), ("boum", "Chaque départ accélère la bombe")], "gage": "un de ceux qui explosent"},
}

# Réponses des faux joueurs du mode test.
REPLIQUES = [
    "un truc très gênant", "ta mère en short", "douze canards et un huissier", "un plan à zéro", "mon banquier en pleurs",
    "la raclette, encore", "un silence de quarante minutes", "un pigeon avec un CV", "deux doigts et beaucoup d'espoir",
    "un tuto YouTube de 2009", "le slip de la honte", "une facture de 800 euros", "mamie au karaoké", "un mail à toute la fac",
    "une table pliante et des regrets", "un ex, évidemment",
]
