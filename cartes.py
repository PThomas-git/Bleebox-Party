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
        p, vues = self.actif(), lambda q: {k: [{"l": l, "e": e} for l, _, e in self.lignes(k, q["txt"][k])] for k in CATS}
        return {
            "sous": self.r["sous"], "profil": self.r["profil"], "profils": list(self.profils),
            "cats": {k: {"nom": v[0], "ic": v[1], "aide": v[2], "ex": v[3], "n": sum(map(len, self.jouables(k))),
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
