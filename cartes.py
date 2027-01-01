# -*- coding: utf-8 -*-
"""Les cartes : celles du jeu (contenu.py), les packs (dossier cartes/) et les réglages.

Un pack est un simple fichier texte, le même pour sauvegarder, importer et exporter :
    [Gages]
    Appelle {A} « mon roi » jusqu'à minuit.
    [Tu préfères]
    Perdre ton téléphone = Perdre ton permis
"""
import json
import os
import re
import time
import unicodedata

import contenu

ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.join(ICI, "cartes")
REGLAGES = os.path.join(DOSSIER, "reglages.json")
JOUEURS = "Cartes des joueurs"  # rempli depuis les téléphones, s'ajoute à tous les profils
DEFAUT = "Par défaut"
ANNEE = str(time.localtime().tm_year + (time.localtime().tm_mon >= 7))
SOUS = "Party"  # sous-nom affiché sous le logo Bleebox

CATS = {  # clé : (nom, dessin, aide, exemple)
    "qui": ("Qui de nous", "doigt", "La phrase commence par « Qui de nous… »", "a déjà vomi dans un Uber ?"),
    "jamais": ("Je n'ai jamais", "diable", "La phrase commence par « Je n'ai jamais… »", "menti sur mon CV"),
    "gage": ("Gages", "boum", "{A} = un prénom au hasard", "Appelle {A} « mon roi » jusqu'à minuit."),
    "gage_alcool": ("Gages alcool", "bouchon", "{A} = un prénom au hasard", "Trinque avec {A}."),
    "punch": ("Punchlines", "bouche", "___ = le trou, {A} = un prénom au hasard", "Le pire tatouage de {A} : ___"),
    "prefere": ("Tu préfères", "prefere", "premier choix = deuxième choix", "Perdre ton téléphone = Perdre ton permis"),
    "bluff": ("Le Bluff", "nez", "{A} = le joueur qui dit la vérité, ___ = le trou", "Le pire achat de {A} : ___"),
    "dessin": ("Dessin pourri", "crayon", "{A} = un prénom au hasard", "{A} en boîte de nuit"),
    "imposteur": ("L'Imposteur", "loupe", "thème = mot, mot, mot", "Au petit-déj = Croissant, Café, Pizza froide"),
    "charge": ("Le Tribunal", "marteau", "La phrase commence par « Karim est accusé·e… »", "d'avoir fini les chips"),
    "aveu": ("Qui a écrit ça ?", "lettre", "Un sujet d'aveu", "Mon pire mensonge à mes parents"),
    "ville": ("Bosnie ou pas", "bosnie", "nom = pays", "Mostar = Bosnie"),
}
# Ce qu'on explique à quelqu'un qui invente une carte : à quoi elle sert, quoi écrire, et l'erreur classique.
# avant : début de phrase déjà écrit. question : à se poser devant l'aperçu. sert : ce que les joueurs en feront.
GUIDE = {
    "qui": {"jeu": "Tout le monde vote pour la personne du groupe qui correspond le mieux.", "ecris": "La fin de la phrase : un défaut, une habitude, une bêtise.", "avant": "Qui de nous…",
            "oui": ["a déjà vomi dans un Uber ?", "survivrait le moins longtemps en prison ?"], "non": ["Karim est nul", "ne désigne personne : on doit pouvoir voter pour n'importe qui"],
            "sert": "Chacun vote pour quelqu'un du groupe", "question": "On peut répondre par le prénom de quelqu'un ici ?"},
    "jamais": {"jeu": "Chacun répond en secret « coupable » ou « innocent », puis on devine combien l'ont fait.", "ecris": "Une chose que certains ont faite et d'autres non.", "avant": "Je n'ai jamais…",
               "oui": ["menti sur mon CV", "fait semblant de dormir pour éviter quelqu'un"], "non": ["j'aime les chiens", "ce n'est pas une chose qu'on a faite ou pas"],
               "sert": "Chacun répond : coupable ou innocent", "question": "On peut répondre « je l'ai fait » ou « je ne l'ai pas fait » ?"},
    "gage": {"jeu": "Le perdant d'un jeu doit le faire tout de suite, devant les autres.", "ecris": "Un ordre clair et faisable ici, en une minute environ.", "joueur": 1,
             "oui": ["Appelle {A} « mon roi » jusqu'à minuit.", "Imite un animal, les autres devinent."], "non": ["Sauter en parachute", "impossible à faire ce soir"],
             "sert": "Le perdant doit le faire maintenant", "question": "C'est faisable ici, ce soir ?"},
    "gage_alcool": {"jeu": "Le perdant d'un jeu doit le faire tout de suite. Seulement si l'alcool est activé.", "ecris": "Un ordre avec une gorgée dedans.", "joueur": 1,
                    "oui": ["Trinque avec {A}.", "Bois 2 gorgées, puis distribues-en 3."], "non": ["La bière", "ce n'est pas un ordre"],
                    "sert": "Le perdant doit le faire maintenant", "question": "On comprend tout de suite quoi faire ?"},
    "punch": {"jeu": "Deux joueurs complètent la même phrase, les autres votent pour la plus drôle.", "ecris": "Une phrase à compléter. Laisse le trou, n'écris pas la réponse.", "joueur": 1, "trou": 1,
              "oui": ["Le pire tatouage de {A} : ___", "Le pire truc à dire à un enterrement : ___"], "non": ["Le pire tatouage : un dauphin", "la réponse est déjà dedans"],
              "sert": "Deux joueurs remplissent le trou", "question": "On peut inventer plein de réponses différentes ?"},
    "prefere": {"jeu": "Chacun choisit son camp, la majorité gagne.", "ecris": "Deux choix aussi durs l'un que l'autre.", "joueur": 1, "champs": "deux",
                "oui": ["Perdre ton téléphone = Perdre ton permis", "Être moche et riche = Être canon et à découvert"], "non": ["Gagner au loto ou se casser une jambe", "trop facile, tout le monde répond pareil"],
                "sert": "Chacun choisit un des deux", "question": "Tu hésiterais vraiment entre les deux ?"},
    "bluff": {"jeu": "Un joueur donne la vraie réponse sur lui, les autres inventent des fausses, puis on cherche la vraie.", "ecris": "Une question sur la vie d'un joueur. Le prénom sera tiré au hasard.", "joueur": 1, "trou": 1,
              "oui": ["Le pire achat de {A} : ___", "Le métier dont {A} rêvait à 8 ans : ___"], "non": ["La capitale de la France : ___", "ça ne parle pas d'un joueur"],
              "sert": "Le joueur tiré au sort dit la vérité, les autres mentent", "question": "N'importe qui ici aurait une vraie réponse ?"},
    "dessin": {"jeu": "Un joueur la dessine, les autres inventent de faux titres.", "ecris": "Une scène courte et bizarre, qu'on peut dessiner.", "joueur": 1,
               "oui": ["{A} en boîte de nuit", "Un vampire à la plage"], "non": ["La liberté", "ça ne se dessine pas"],
               "sert": "Un joueur doit dessiner ça", "question": "Tu saurais quoi dessiner ?"},
    "imposteur": {"jeu": "Tout le monde reçoit le même mot, sauf l'imposteur. Chacun donne un indice pour prouver qu'il le connaît.", "ecris": "Un thème, puis au moins 4 mots de ce thème. Des mots, pas des phrases.", "champs": "mots",
                  "oui": ["Au petit-déj = Croissant, Café, Confiture, Pizza froide", "Métiers = Dentiste, Curé, Huissier, Dictateur"], "non": ["Hier j'ai mangé un croissant", "une phrase : on ne peut pas la faire deviner"],
                  "sert": "Un de ces mots sera le mot secret", "question": "Chaque mot va avec le thème, et tout le monde le connaît ?"},
    "charge": {"jeu": "Un joueur est accusé, un autre le défend à voix haute, le jury juge.", "ecris": "Un crime ridicule, à défendre à l'oral.", "avant": "Karim est accusé·e d'avoir…",
               "oui": ["fini les chips", "pété dans un ascenseur et accusé un enfant"], "non": ["Karim est moche", "ce n'est pas un crime, rien à défendre"],
               "sert": "L'avocat devra défendre ça", "question": "On pourrait trouver des excuses à ça ?"},
    "aveu": {"jeu": "Tout le monde répond à ton sujet par un aveu anonyme, puis on devine qui a écrit quoi.", "ecris": "Le sujet, pas ton aveu. Ce sont les autres qui avouent.",
             "oui": ["Mon pire mensonge à mes parents", "Un truc que j'ai cassé sans jamais l'avouer"], "non": ["J'ai cassé le vase de ma mère", "c'est un aveu : écris plutôt le sujet"],
             "sert": "Chacun devra avouer quelque chose là-dessus", "question": "Tout le monde ici aurait un truc à avouer là-dessus ?"},
    "ville": {"jeu": "Un nom s'affiche, on a 7 secondes pour dire si c'est en Bosnie.", "ecris": "Un vrai nom de ville, ou un piège qui sonne pareil.", "champs": "ville",
              "oui": ["Mostar = Bosnie", "Bergerac = Dordogne"], "non": ["J'adore la Bosnie", "ce n'est pas un nom"],
              "sert": "Les joueurs répondent : Bosnie ou pas", "question": "Tu es sûr·e de la réponse ?"},
}
THEMES = {  # clé : (nom, dessin, mots qui classent une carte du jeu dans ce thème)
    "sexe": ("Sexe", "bouche", r"sex|couch|nude|orgasm|jou(ir|ie|iss)|porno|pénis|clitoris|accouch|film x|onlyfans|plan (cul|à trois)|partouz|érecti|"
             r"capote|lubrifi|strip|masturb|crush|tinder|fétiche|conquête|partenaires|coquin|simule|l'amour|(?<!pèterait )au lit|en plein acte|orgie|naturiste|"
             r"nécrophil|téton|érotique|gynéco|fais une danse sexy|rencard|embrass|mate sous|position préférée|sensuel|coup de l'année"),
    "alcool": ("Alcool", "bouchon", r"gorgée|\bboi[ts]\b|\bbu de|bière|alcool|trinqu|bourré|\bcuite|barman|tournée|gueule de bois|champagne|tequila|vomi|gnôle"),
    "crade": ("Crade", "nez", r"vomi|pipi|merde|crotte|pèter|pété|pèterait|roter|slip|lécher|intestin|brosse à dents|kebab|chaussettes|\baisselle|chier|dégueulasse|hémorroïde|\bpet\b|caleçon"),
    "bosnie": ("Bosnie", "bosnie", r"bosnie|balkans|slobodan|mostar"),
    "etudes": ("Études", "lettre", r"étudiant|\bfac\b|\bprof\b(?! de sport)|master|licence|partiel|crous|diplôme|examen|stage"),
    "ex": ("Ex et couples", "lettre", r"\bex\b|célibataire|rupture|larguer|ghost|mariage|marierait|rencard|stalk"),
}
DEBUTS = {"qui": r"^qui de nous\W*", "jamais": r"^je n.ai jamais\W*", "charge": r"^(\S+ )?est accusé\S*\s+"}
TITRE = r"\s*\[(.+)\]\s*(seulement)?\s*$"


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if c.isalnum() or c.isspace())
    return re.sub(r"^(un|une|des|du|de la|le|la|les|de|d|l)\s+", "", " ".join(s.split()))


def nettoie(s, n):
    return " ".join(str(s).split())[:n]


def carte(k, ligne):
    """Transforme une ligne de texte en carte, ou explique ce qui cloche."""
    ligne = " ".join(ligne.split())
    if len(ligne) > (400 if k == "imposteur" else 180):
        raise ValueError("trop long")
    if k in ("prefere", "imposteur", "ville"):
        a, _, b = (x.strip() for x in ligne.rpartition("="))
        if not a or not b:
            raise ValueError("il manque le « = »" if "=" not in ligne else "il manque un côté du « = »")
        if k == "imposteur":
            mots = [m.strip() for m in b.split(",") if m.strip()]
            if not mots:
                raise ValueError("il manque les mots")
            return a, mots
        if k == "ville":
            oui = norm(b).startswith("bosnie") or norm(b) == "oui"
            return a, oui, "Bosnie-Herzégovine" if oui else b
        return a, b
    if k == "bluff" and ("{A}" not in ligne or "=" in ligne):
        raise ValueError("il manque {A}" if "{A}" not in ligne else "enlève le « = » et la réponse")
    if k in DEBUTS:
        ligne = re.sub(DEBUTS[k], "", ligne, flags=re.I)
    if not ligne:
        raise ValueError("ligne vide")
    if k == "qui" and ligne[-1] not in "?!":
        ligne += " ?"
    if k == "charge" and not re.match(r"(d['’]|de |du |des )", ligne, re.I):
        ligne = "d'avoir " + ligne
    return ligne


PARTICIPE = r"(pas |bien |mal |trop |vraiment |presque |osé |tout |déjà |été )*\S*(é|ée|és|ées|i|is|it|u|us|ert|ait|aint|eint|oint|ort|os)\b"


def verifie(k, txt):
    """Carte écrite par quelqu'un qui ne connaît peut-être pas le jeu : renvoie la ligne propre, ou explique quoi changer.
    Plus exigeant que carte(), qui accepte tout ce qui est jouable."""
    txt = " ".join(txt.split())
    if k in DEBUTS:
        txt = re.sub(DEBUTS[k], "", txt, flags=re.I)
    if k == "jamais":
        txt = re.sub(r"^jamais\W+", "", txt, flags=re.I)
    if len(re.findall(r"[^\W\d_]", txt)) < 2:
        raise ValueError("Écris ta carte d'abord.")
    if re.match(TITRE, txt, re.I) or txt.startswith("#"):
        raise ValueError("Commence par une lettre.")
    g = GUIDE[k]
    if re.search(r"[{}]", txt.replace("{A}", "")) or "{A}" in txt and not g.get("joueur"):
        raise ValueError("Pas d'accolades ici." if g.get("joueur") else "Pas de prénom au hasard dans ce jeu.")
    if "__" in txt and not g.get("trou"):
        raise ValueError("Pas de trou à remplir dans ce jeu.")
    je = re.match(r"(je|j['’]|tu|il|elle|on)(\b|(?<=['’]))", txt, re.I)
    if k == "qui" and je:
        raise ValueError("Ta phrase suit « Qui de nous… ». Exemple : a déjà vomi dans un Uber ?")
    if k == "jamais" and not re.match(PARTICIPE, txt, re.I):
        raise ValueError("Ta phrase suit « Je n'ai jamais… ». Écris « mangé », « menti », « fait »… pas « manger » ni « je mange ».")
    if k in ("gage", "gage_alcool"):
        if je or txt.endswith("?") or re.match(r"\w+(er|ir)\b|boire\b", txt, re.I):
            raise ValueError("Un gage est un ordre. Exemple : " + g["oui"][0].replace("{A}", "Karim"))
        if len(txt.split()) < 3:
            raise ValueError("Trop court : dis exactement quoi faire.")
        if k == "gage_alcool" and not re.search(THEMES["alcool"][2] + r"|\bboi|\bbuv|verre|shot|cul sec|pinte", txt, re.I):
            raise ValueError("Il manque la gorgée. Sinon, mets ta carte dans « Gages ».")
    if k in ("punch", "bluff"):
        if k == "bluff" and "{A}" not in txt:
            raise ValueError("Ça doit parler d'un joueur : touche « + un prénom » là où il va dans la phrase.")
        if je and "___" not in txt:
            raise ValueError("Écris la phrase à compléter, pas ta réponse. Exemple : " + g["oui"][0].replace("{A}", "Karim"))
        txt = re.sub(r"_{2,}", "___", txt)
        if "___" not in txt:
            if re.search(r":\s*\S", txt):
                raise ValueError("N'écris pas la réponse : remplace-la par un trou, les joueurs la trouveront.")
            txt = txt.rstrip(" :.?…") + " : ___"
        if txt.count("___") > 1:
            raise ValueError("Un seul trou par phrase.")
    if k == "dessin":
        if je or txt.endswith("?"):
            raise ValueError("Écris une scène à dessiner. Exemple : Un vampire à la plage")
        if len(txt) > 70:
            raise ValueError("Trop long à dessiner : 70 lettres maximum.")
    if k == "aveu":
        if re.match(r"j['’]|je\b", txt, re.I):
            raise ValueError("Ça, c'est un aveu. Écris le sujet, les autres avoueront. Exemple : Mon pire mensonge à mes parents")
        if not re.match(r"(mon|ma|mes|un|une|le|la|les|ce|celui|celle|l['’]|quelque chose|quelqu['’]un)(\b|(?<=['’]))", txt, re.I) or len(txt.split()) < 2:
            raise ValueError("Commence par « Mon pire… », « Un truc que j'ai… » ou « La fois où… »")
    if k == "charge":
        if je or re.match(r"(est|a|sont|ont)\b", txt, re.I):
            raise ValueError("Ta phrase suit « Karim est accusé·e d'avoir… ». Exemple : fini les chips")
        if not re.match(r"(d['’]|de |du |des )", txt, re.I) and not re.match(PARTICIPE, txt, re.I):
            raise ValueError("Ta phrase suit « Karim est accusé·e d'avoir… ». Écris « volé », « mangé », « fait »…")
    if k in ("prefere", "imposteur", "ville"):
        a, e, b = (x.strip() for x in txt.partition("="))
        if not a or not b:
            raise ValueError({"prefere": "Il faut deux choix.", "imposteur": "Il faut un thème et des mots.", "ville": "Il faut un nom et sa réponse."}[k])
        if "=" in b:
            raise ValueError("Enlève le signe « = ».")
        if k == "prefere" and norm(a) == norm(b):
            raise ValueError("Tes deux choix sont les mêmes.")
        if k == "ville" and len(a.split()) > 4:
            raise ValueError("Juste un nom, pas une phrase.")
        if k == "imposteur":
            mots = [m.strip() for m in b.split(",") if m.strip()]
            if len(a) > 50:
                raise ValueError("Ton thème est trop long. Exemple : Au petit-déj")
            for m in mots:
                if len(m.split()) > 3 or len(m) > 25 or re.search(r"[.?!]", m) or re.match(r"(je|tu|il|elle|on|nous|vous)\s|j['’]", m, re.I):
                    raise ValueError("« %s » est une phrase. Il faut un mot, 3 au maximum (comme « Pizza froide »)." % m)
            if len({norm(m) for m in mots}) < len(mots):
                raise ValueError("Tu as mis deux fois le même mot.")
            if len(mots) < 4:
                raise ValueError("Il faut au moins 4 mots, sinon l'imposteur devine trop vite.")
            b = ", ".join(mots)
        txt = a + " = " + b
    l = carte(k, txt)
    return l if isinstance(l, str) else txt


def conseil(k, ligne):
    """Pour l'éditeur du PC : ce qui semble hors sujet, sans empêcher la carte d'être jouée."""
    try:
        verifie(k, ligne)
    except ValueError as e:
        return str(e)


def themes_de(k, ligne):
    if k == "gage_alcool":
        return ["alcool"]
    if k == "ville":
        return ["bosnie"]
    return [t for t, v in THEMES.items() if re.search(v[2], ligne, re.I)]


def _base():
    c = contenu
    egal = lambda l: ["%s = %s" % (a, b) for a, b in l]
    b = {"qui": c.QUI, "jamais": c.JAMAIS, "gage": c.GAGES, "gage_alcool": c.GAGES_ALCOOL, "punch": c.PUNCHLINES,
         "prefere": egal(c.PREFERES), "bluff": c.BLUFF, "dessin": c.DESSINS,
         "imposteur": egal((t, ", ".join(m)) for t, m in c.IMPOSTEUR.items()), "charge": c.CHARGES, "aveu": c.AVEUX,
         "ville": ["%s = %s" % (v[0], v[2]) for v in c.VILLES]}
    return {k: [(l, themes_de(k, l)) for l in (x.replace("{ANNEE}", ANNEE) for x in b[k])] for k in CATS}


BASE = _base()


def vide():
    """Un profil neuf : aucune carte perso, toutes les cartes du jeu allumées."""
    return {"txt": {c: "" for c in CATS}, "themes_off": [], "base_off": [], "off": {}, "on": {}}  # on : gardées malgré un thème ou un jeu coupé


def copie(p):
    return {"txt": dict(p["txt"]), "themes_off": list(p["themes_off"]), "base_off": list(p["base_off"]),
            "off": {k: list(l) for k, l in p["off"].items()}, "on": {k: list(l) for k, l in p["on"].items()}}


def allumee(p, k, l, themes):
    """Une carte du jeu est-elle jouée dans ce profil ?"""
    if l in p["off"].get(k, []):
        return False
    return l in p["on"].get(k, []) or not (k in p["base_off"] or set(themes) & set(p["themes_off"]))


def analyse(txt):
    """Texte d'un profil -> cartes perso et tout ce qui y est coupé."""
    p, k, sans, avec = vide(), None, False, False
    d = {c: [] for c in CATS}
    titres = {norm(v[0]): c for c, v in CATS.items()}
    themes = {norm(v[0]): t for t, v in THEMES.items()}
    for l in txt.lstrip("\ufeff").splitlines():
        t = re.match(TITRE, l, re.I)
        if t:
            nom, deux, reste = t.group(1).partition(":")
            sans, avec = norm(nom) == "sans", norm(nom) == "avec"
            if sans and norm(reste) in ("themes", "jeux"):
                k = norm(reste)
            elif sans or avec or not deux:
                k = titres.get(norm(reste if sans or avec else nom))
                if k and t.group(2):
                    p["base_off"].append(k)
        elif k and not l.lstrip().startswith("#"):
            x = " ".join(l.split())
            if avec:
                if x:
                    p["on"].setdefault(k, []).append(x)
            elif not sans:
                d[k].append(l)
            elif k == "themes":
                if norm(x) in themes:
                    p["themes_off"].append(themes[norm(x)])
            elif k == "jeux":
                if norm(x) in titres:
                    p["base_off"].append(titres[norm(x)])
            elif x:
                p["off"].setdefault(k, []).append(x)
    p["txt"] = {c: "\n".join(x).strip("\n") for c, x in d.items()}
    return p


def en_texte(nom, p):
    t = ["# %s : une carte par ligne. Les parties [Sans : …] sont ce que ce profil coupe, [Avec : …] ce qu'il garde quand même." % nom]
    for c, v in CATS.items():
        ls = [l for l in p["txt"][c].splitlines() if l.strip() and not re.match(TITRE, l, re.I)]
        if ls:
            t += ["", "[%s]" % v[0]] + ls
    if p["themes_off"]:
        t += ["", "[Sans : thèmes]"] + [THEMES[x][0] for x in p["themes_off"]]
    if p["base_off"]:
        t += ["", "[Sans : jeux]"] + [CATS[x][0] for x in p["base_off"]]
    for c, v in CATS.items():
        if p["off"].get(c):
            t += ["", "[Sans : %s]" % v[0]] + p["off"][c]
        if p["on"].get(c):
            t += ["", "[Avec : %s]" % v[0]] + p["on"][c]
    return "\n".join(t) + "\n"


def ecrit(chemin, txt):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin + ".tmp", "w", encoding="utf-8") as f:
        f.write(txt)
    for essai in range(5):
        try:
            return os.replace(chemin + ".tmp", chemin)
        except PermissionError:  # Windows : un antivirus lit parfois le fichier au même moment
            if essai == 4:
                raise
            time.sleep(.05)


def nom_propre(s, defaut="Mon profil"):
    n = nettoie(re.sub(r"[^\w '’!-]", " ", str(s)), 30).strip() or defaut
    return n + " !" if re.match(r"(con|prn|aux|nul|com\d|lpt\d)$", n, re.I) else n  # noms interdits sous Windows


class Cartes:
    """Un profil est actif à la fois. "" est « Par défaut » : le jeu tel quel, jamais modifié."""

    def __init__(self):
        self.r = {"sous": SOUS, "profil": "", "joueurs_off": False, "joueurs_sans": {}}
        self.profils = {}
        self.des_joueurs = vide()
        neuf = not os.path.isdir(DOSSIER)
        self.relit()
        ancien = os.path.join(ICI, "perso.txt")  # première version : un seul fichier
        if neuf and os.path.exists(ancien):
            with open(ancien, encoding="utf-8-sig", errors="replace") as f:
                p = analyse(f.read())
            try:
                self.sauve("Mes cartes", p)
                self.sauve_reglages()
            except OSError:
                self.profils["Mes cartes"] = p

    def relit(self):
        lu = {}
        try:
            with open(REGLAGES, encoding="utf-8") as f:
                lu = json.load(f)
            self.r.update({k: v for k, v in lu.items() if k in self.r and isinstance(v, type(self.r[k]))})
        except (OSError, ValueError, AttributeError):
            pass
        try:
            noms = sorted(f[:-4] for f in os.listdir(DOSSIER) if f.endswith(".txt"))
        except OSError:
            return
        self.profils = {}
        for n in noms:
            with open(self.chemin(n), encoding="utf-8-sig", errors="replace") as f:
                p = analyse(f.read())
            if n == JOUEURS:
                self.des_joueurs = p
            else:
                self.profils[n] = p
        if isinstance(lu, dict) and "packs_off" in lu:
            self.migre(lu)
        if self.r["profil"] not in self.profils:
            self.r["profil"] = ""

    def migre(self, lu):
        """Avant les profils, ce qui était coupé l'était pour tout le monde."""
        coupe = [t for t in lu.get("themes_off", []) if t in THEMES], [k for k in lu.get("base_off", []) if k in CATS], \
            {k: l for k, l in lu.get("off", {}).items() if k in CATS and l}
        try:
            if any(coupe):
                noms = list(self.profils) or ["Mes cartes"]
                for n in noms:
                    p = copie(self.profils.get(n) or vide())
                    p["themes_off"], p["base_off"], p["off"] = coupe
                    self.sauve(n, copie(p))
                self.r["profil"] = "Mes cartes" if "Mes cartes" in noms else noms[0]
            self.r["joueurs_off"] = JOUEURS in lu.get("packs_off", [])
            self.sauve_reglages()
        except OSError:
            pass

    @staticmethod
    def chemin(nom):
        return os.path.join(DOSSIER, nom + ".txt")

    def sauve(self, nom, p):
        ecrit(self.chemin(nom), en_texte(nom, p))
        if nom == JOUEURS:
            self.des_joueurs = p
        else:
            self.profils[nom] = p

    def sauve_reglages(self):
        ecrit(REGLAGES, json.dumps(self.r, ensure_ascii=False, indent=1))

    def actif(self):
        return self.profils.get(self.r["profil"]) or vide()

    def lignes(self, k, txt):
        """[(ligne, carte ou None, erreur)]"""
        out, vues = [], set()
        for l in txt.splitlines():
            l = " ".join(l.split())
            if l and l not in vues:
                vues.add(l)
                try:
                    out.append((l, carte(k, l), None))
                except ValueError as e:
                    out.append((l, None, str(e)))
        return out

    def jouables(self, k):
        """(cartes du jeu, cartes perso et cartes des joueurs) encore allumées."""
        p = self.actif()
        off = set(p["off"].get(k, []))
        base = [carte(k, l) for l, t in BASE[k] if allumee(p, k, l, t)]
        lots = [(p, off)]
        if not self.r["joueurs_off"]:
            lots.append((self.des_joueurs, set(self.r["joueurs_sans"].get(k, []))))
        miennes = []
        for q, sans in lots:
            miennes += [c for l, c, _ in self.lignes(k, q["txt"][k]) if c and l not in sans and c not in miennes]
        return base, miennes

    def themes_off(self):
        return set(self.actif()["themes_off"])

    def theme(self, t):
        return t not in self.themes_off()

    def etat(self):
        p, vues = self.actif(), lambda q: {k: [{"l": l, "e": e, "w": None if e else conseil(k, l)} for l, _, e in self.lignes(k, q["txt"][k])] for k in CATS}
        return {
            "sous": self.r["sous"], "profil": self.r["profil"], "profils": list(self.profils),
            "cats": {k: {"nom": v[0], "ic": v[1], "aide": v[2], "ex": v[3], "guide": GUIDE[k], "n": sum(map(len, self.jouables(k))),
                         "base": [{"l": l, "t": t, "oui": allumee(p, k, l, t)} for l, t in BASE[k]]} for k, v in CATS.items()},
            "themes": {k: {"nom": v[0], "ic": v[1], "off": k in p["themes_off"]} for k, v in THEMES.items()},
            "txt": p["txt"], "lignes": vues(p), "off": p["off"], "base_off": p["base_off"],
            "joueurs": {"off": self.r["joueurs_off"], "lignes": vues(self.des_joueurs), "sans": self.r["joueurs_sans"]}}

    def libre(self, nom):
        n, i, pris = nom, 2, {p.lower() for p in list(self.profils) + [DEFAUT, JOUEURS]}
        while n.lower() in pris:
            n, i = "%s %d" % (nom, i), i + 1
        return n

    def ajoute(self, k, txt):
        """Carte envoyée depuis un téléphone."""
        txt = " ".join(str(txt).split())
        c = carte(k, txt)
        p = copie(self.des_joueurs)
        ls = [l for l in p["txt"][k].splitlines() if l.strip()]
        if len(ls) >= 200:
            raise ValueError("Il y a déjà assez de cartes ici.")
        if re.match(TITRE, txt, re.I) or txt.startswith("#"):
            raise ValueError("Commence par une lettre.")
        if txt not in ls:
            p["txt"][k] = "\n".join(ls + [txt])
            self.sauve(JOUEURS, p)
        return c

    def action(self, d):
        a, r = d["a"], self.r
        bascule = lambda l, x, off: [y for y in l if y != x] + ([x] if off else [])
        out = {}
        if a in ("ecrit", "theme", "base", "carte"):  # ce qui modifie un profil
            n = d.get("profil") or r["profil"]
            if n and n not in self.profils:
                raise ValueError("Ce profil n'existe plus.")
            if not n:  # on ne touche pas à « Par défaut » : on en part
                n = out["cree"] = self.libre("Mon profil")
            p = copie(self.profils.get(n) or vide())
            k = d["k"]
            if k not in (THEMES if a == "theme" else CATS):
                raise ValueError("Action inconnue.")
            if a == "ecrit":
                p["txt"][k] = str(d["txt"])
            elif a == "carte":
                l = " ".join(str(d["l"]).split())
                p["off"][k] = bascule(p["off"].get(k, []), l, d["off"])
                p["on"][k] = [x for x in p["on"].get(k, []) if x != l]
                t = dict(BASE[k]).get(l)
                if not d["off"] and t is not None and not allumee(p, k, l, t):  # son thème ou son jeu est coupé : on la garde quand même
                    p["on"][k].append(l)
            else:
                ou = "themes_off" if a == "theme" else "base_off"
                p[ou] = bascule(p[ou], k, d["off"])
                if d["off"]:  # couper, c'est tout couper : on rallume ensuite les cartes voulues
                    for c in p["on"]:
                        themes = dict(BASE[c])
                        p["on"][c] = [l for l in p["on"][c] if (k not in themes.get(l, []) if a == "theme" else c != k)]
            self.sauve(n, p)
            if "cree" not in out:
                return out
            r["profil"] = n
        elif a == "choisit" and (d["profil"] == "" or d["profil"] in self.profils):
            r["profil"] = d["profil"]
        elif a == "joueurs":
            r["joueurs_off"] = bool(d["off"])
        elif a == "carte_joueur" and d["k"] in CATS:
            r["joueurs_sans"][d["k"]] = bascule(r["joueurs_sans"].get(d["k"], []), str(d["l"]), d["off"])
        elif a == "sous":
            r["sous"] = nettoie(re.sub(r"[^\w '’!?.-]", "", str(d["sous"])), 18).strip()
        elif a in ("cree", "importe"):
            p = vide()
            if a == "importe":
                p = analyse(str(d["txt"]))
                if p == vide():
                    raise ValueError("Aucune carte trouvée. Il faut un titre comme [Gages], puis une carte par ligne.")
            n = self.libre(nom_propre(re.sub(r"\.txt$", "", str(d["nom"]), flags=re.I)))
            self.sauve(n, p)
            r["profil"] = n
        elif a == "renomme" and r["profil"]:
            avant, voulu = r["profil"], nom_propre(d["nom"])
            if voulu != avant:
                p = self.profils.pop(avant)
                n = self.libre(voulu)
                os.replace(self.chemin(avant), self.chemin(n))
                self.sauve(n, p)
                r["profil"] = n
        elif a == "supprime" and r["profil"]:
            n = r["profil"]
            os.makedirs(os.path.join(DOSSIER, "corbeille"), exist_ok=True)
            os.replace(self.chemin(n), os.path.join(DOSSIER, "corbeille", "%s %d.txt" % (n, time.time())))
            del self.profils[n]
            r["profil"] = ""
        else:
            raise ValueError("Action inconnue.")
        self.sauve_reglages()
        return out
