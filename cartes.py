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
JOUEURS = "Cartes des joueurs"  # pack rempli depuis les téléphones
ANNEE = str(time.localtime().tm_year + (time.localtime().tm_mon >= 7))
SOUS = "Party"  # sous-nom affiché sous le logo Bleebox

CATS = {  # clé : (nom, dessin, aide, exemple)
    "qui": ("Qui de nous", "doigt", "La phrase commence par « Qui de nous… »", "a déjà vomi dans un Uber ?"),
    "jamais": ("Je n'ai jamais", "diable", "La phrase commence par « Je n'ai jamais… »", "menti sur mon CV"),
    "gage": ("Gages", "boum", "{A} = un prénom au hasard", "Appelle {A} « mon roi » jusqu'à minuit."),
    "gage_alcool": ("Gages alcool", "bouchon", "{A} = un prénom au hasard", "Trinque avec {A}."),
    "punch": ("Punchlines", "bouche", "___ = le trou, {A} = un prénom au hasard", "Le pire tatouage de {A} : ___"),
    "prefere": ("Tu préfères", "prefere", "premier choix = deuxième choix", "Perdre ton téléphone = Perdre ton permis"),
    "bluff": ("Le Bluff", "nez", "question = vraie réponse, ___ = le trou", "Mon premier boulot, c'était ___ = clown"),
    "dessin": ("Dessin pourri", "crayon", "{A} = un prénom au hasard", "{A} en boîte de nuit"),
    "imposteur": ("L'Imposteur", "loupe", "thème = mot, mot, mot", "Au petit-déj = Croissant, Café, Pizza froide"),
    "charge": ("Le Tribunal", "marteau", "La phrase commence par « Karim est accusé·e… »", "d'avoir fini les chips"),
    "aveu": ("Qui a écrit ça ?", "lettre", "Un sujet d'aveu", "Mon pire mensonge à mes parents"),
    "ville": ("Bosnie ou pas", "bosnie", "nom = pays", "Mostar = Bosnie"),
}
THEMES = {  # clé : (nom, dessin, mots qui classent une carte du jeu dans ce thème)
    "sexe": ("Sexe", "bouche", r"sex|couch|nude|orgasm|jou(ir|ie|iss)|porno|pénis|clitoris|accouch|film x|onlyfans|plan (cul|à trois)|partouz|érecti|"
             r"capote|lubrifi|strip|masturb|crush|tinder|fétiche|conquête|partenaires|coquin|simule|l'amour|au lit|en plein acte|orgie|naturiste|"
             r"nécrophil|téton|érotique|gynéco|slobodan|fais une danse sexy|rencard|embrass|mate sous|position préférée|sensuel|coup de l'année"),
    "alcool": ("Alcool", "bouchon", r"gorgée|\bboi[ts]\b|\bbu de|bière|alcool|trinqu|bourré|barman|tournée|gueule de bois|champagne|tequila|vomi|gnôle"),
    "crade": ("Crade", "nez", r"vomi|pipi|merde|crotte|pèter|pété|pèterait|roter|slip|lécher|intestin|brosse à dents|kebab|chaussettes|aisselle"),
    "bosnie": ("Bosnie", "bosnie", r"bosnie|balkans|slobodan|mostar"),
    "etudes": ("Études", "lettre", r"étudiant|\bfac\b|\bprof\b|master|licence|partiel|crous|diplôme|examen|stage"),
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
    if k in ("prefere", "bluff", "imposteur", "ville"):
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
         "prefere": egal(c.PREFERES), "bluff": egal(c.BLUFF), "dessin": c.DESSINS,
         "imposteur": egal((t, ", ".join(m)) for t, m in c.IMPOSTEUR.items()), "charge": c.CHARGES, "aveu": c.AVEUX,
         "ville": ["%s = %s" % (v[0], v[2]) for v in c.VILLES]}
    return {k: [(l, themes_de(k, l)) for l in (x.replace("{ANNEE}", ANNEE) for x in b[k])] for k in CATS}


BASE = _base()


def analyse(txt):
    """Texte d'un pack -> ({clé: texte}, [catégories « seulement »])."""
    d, k, seuls = {c: [] for c in CATS}, None, []
    titres = {norm(v[0]): c for c, v in CATS.items()}
    for l in txt.lstrip("\ufeff").splitlines():
        t = re.match(TITRE, l, re.I)
        if t and norm(t.group(1)) in titres:
            k = titres[norm(t.group(1))]
            if t.group(2):
                seuls.append(k)
        elif k and not l.lstrip().startswith("#"):
            d[k].append(l)
    return {c: "\n".join(x).strip("\n") for c, x in d.items()}, seuls


def en_texte(nom, d):
    t = ["# %s : une carte par ligne" % nom]
    for c, v in CATS.items():
        ls = [l for l in d[c].splitlines() if l.strip() and not re.match(TITRE, l, re.I)]
        if ls:
            t += ["", "[%s]" % v[0]] + ls
    return "\n".join(t) + "\n"


def ecrit(chemin, txt):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin + ".tmp", "w", encoding="utf-8") as f:
        f.write(txt)
    os.replace(chemin + ".tmp", chemin)


def nom_propre(s, defaut="Pack"):
    return nettoie(re.sub(r"[^\w '’!-]", " ", str(s)), 30).strip() or defaut


class Cartes:
    def __init__(self):
        self.r = {"sous": SOUS, "packs_off": [], "themes_off": [], "off": {}, "base_off": []}
        self.packs = {}
        self.relit()
        ancien = os.path.join(ICI, "perso.txt")  # première version : un seul fichier
        if not os.path.isdir(DOSSIER):
            d, seuls = {c: "" for c in CATS}, []
            if os.path.exists(ancien):
                with open(ancien, encoding="utf-8-sig", errors="replace") as f:
                    d, seuls = analyse(f.read())
            self.r["base_off"] = seuls
            try:
                self.sauve("Mes cartes", d)
                self.sauve_reglages()
            except OSError:
                self.packs["Mes cartes"] = d

    def relit(self):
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
        self.packs = {}
        for n in noms:
            with open(self.chemin(n), encoding="utf-8-sig", errors="replace") as f:
                self.packs[n] = analyse(f.read())[0]

    @staticmethod
    def chemin(nom):
        return os.path.join(DOSSIER, nom + ".txt")

    def sauve(self, nom, d):
        ecrit(self.chemin(nom), en_texte(nom, d))
        self.packs[nom] = d

    def sauve_reglages(self):
        ecrit(REGLAGES, json.dumps(self.r, ensure_ascii=False, indent=1))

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
        """(cartes du jeu, cartes des packs) encore allumées."""
        off, toff = set(self.r["off"].get(k, [])), set(self.r["themes_off"])
        base = [] if k in self.r["base_off"] else [carte(k, l) for l, t in BASE[k] if l not in off and not toff & set(t)]
        miennes = []
        for n, d in self.packs.items():
            if n not in self.r["packs_off"]:
                miennes += [c for l, c, _ in self.lignes(k, d[k]) if c and l not in off and c not in miennes]
        return base, miennes

    def theme(self, t):
        return t not in self.r["themes_off"]

    def etat(self):
        return {
            "sous": self.r["sous"], "joueurs": JOUEURS,
            "cats": {k: {"nom": v[0], "ic": v[1], "aide": v[2], "ex": v[3], "n": sum(map(len, self.jouables(k))),
                         "base": [{"l": l, "t": t} for l, t in BASE[k]]} for k, v in CATS.items()},
            "themes": {k: {"nom": v[0], "ic": v[1], "off": not self.theme(k)} for k, v in THEMES.items()},
            "packs": {n: {"off": n in self.r["packs_off"], "txt": d,
                          "lignes": {k: [{"l": l, "e": e} for l, _, e in self.lignes(k, d[k])] for k in CATS}}
                      for n, d in self.packs.items()},
            "off": self.r["off"], "base_off": self.r["base_off"]}

    def libre(self, nom):
        n, i, pris = nom, 2, {p.lower() for p in self.packs}
        while n.lower() in pris:
            n, i = "%s %d" % (nom, i), i + 1
        return n

    def ajoute(self, k, txt):
        """Carte envoyée depuis un téléphone."""
        txt = " ".join(str(txt).split())
        c = carte(k, txt)
        d = dict(self.packs.get(JOUEURS) or {x: "" for x in CATS})
        ls = [l for l in d[k].splitlines() if l.strip()]
        if len(ls) >= 200:
            raise ValueError("Il y a déjà assez de cartes ici.")
        if re.match(TITRE, txt, re.I) or txt.startswith("#"):
            raise ValueError("Commence par une lettre.")
        if txt not in ls:
            d[k] = "\n".join(ls + [txt])
            self.sauve(JOUEURS, d)
        return c

    def action(self, d):
        a, r = d["a"], self.r
        bascule = lambda l, x, off: [y for y in l if y != x] + ([x] if off else [])
        if a == "ecrit":
            n, k, txt = d["pack"], d["k"], str(d["txt"])
            p = dict(self.packs[n])
            # ce qu'un téléphone a ajouté entre-temps n'est pas perdu
            avant = set(str(d.get("avant", p[k])).splitlines())
            plus = [l for l in p[k].splitlines() if l.strip() and l not in avant and l not in txt.splitlines()]
            p[k] = "\n".join(([txt.rstrip("\n")] if plus and txt.strip() else [txt] if not plus else []) + plus)
            self.sauve(n, p)
        elif a == "theme" and d["k"] in THEMES:
            r["themes_off"] = bascule(r["themes_off"], d["k"], d["off"])
        elif a == "pack" and d["pack"] in self.packs:
            r["packs_off"] = bascule(r["packs_off"], d["pack"], d["off"])
        elif a == "base" and d["k"] in CATS:
            r["base_off"] = bascule(r["base_off"], d["k"], d["off"])
        elif a == "carte" and d["k"] in CATS:
            r["off"][d["k"]] = bascule(r["off"].get(d["k"], []), str(d["l"]), d["off"])
        elif a == "sous":
            r["sous"] = nettoie(re.sub(r"[^\w '’!?.-]", "", str(d["sous"])), 18).strip()
        elif a == "cree":
            n = self.libre(nom_propre(d["nom"]))
            self.sauve(n, {k: "" for k in CATS})
            return {"pack": n}
        elif a == "importe":
            p, _ = analyse(str(d["txt"]))
            if not any(p.values()):
                raise ValueError("Aucune carte trouvée. Il faut un titre comme [Gages], puis une carte par ligne.")
            n = self.libre(nom_propre(re.sub(r"\.txt$", "", str(d["nom"]), flags=re.I)))
            self.sauve(n, p)
            return {"pack": n}
        elif a == "supprime" and d["pack"] in self.packs:
            n = d["pack"]
            os.makedirs(os.path.join(DOSSIER, "corbeille"), exist_ok=True)
            os.replace(self.chemin(n), os.path.join(DOSSIER, "corbeille", "%s %d.txt" % (n, time.time())))
            del self.packs[n]
            r["packs_off"] = bascule(r["packs_off"], n, False)
        else:
            raise ValueError("Action inconnue.")
        if a != "ecrit":
            self.sauve_reglages()
        return {}
