# -*- coding: utf-8 -*-
"""Bleebox. Lancement : python3 server.py  (aucune dépendance)

Options : --port 8000   --ip 192.168.1.20 (si le QR code affiche la mauvaise adresse)
"""
import argparse
import json
import math
import os
import random
import re
import secrets
import socket
import threading
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, urlparse

import cartes
import contenu
from cartes import nettoie, norm

ICI = os.path.dirname(os.path.abspath(__file__))
VITESSE = float(os.environ.get("VITESSE", "1"))  # > 1 accélère les temps (tests)
COULEURS = ["#ff4fa3", "#ff8a1f", "#9b70ff", "#ffe03a", "#2ee07a", "#ff5147",
            "#19c8f0", "#c8f04a", "#ffb3da", "#c99a6a"]
MAX_JOUEURS = len(COULEURS)
DODO = 10  # secondes sans nouvelles d'un téléphone avant que son Blee s'endorme
PATIENCE = 30  # secondes pendant lesquelles une question attend un joueur endormi
CATS_TEL = {k: {"nom": v[0], "ic": v[1], "aide": v[2], "ex": v[3]} for k, v in cartes.CATS.items()}

cond = threading.Condition()


class Stop(Exception):
    """L'hôte arrête la partie."""


class Pioche:
    """Tire sans répétition, et remélange quand tout est passé."""

    def __init__(self, items=()):
        self.items, self.miennes = list(items), []
        self.reste, self.a_venir = [], []

    def charge(self, items, miennes):
        """Les cartes des packs sortent en premier."""
        self.a_venir = [x for x in miennes if x in self.a_venir or x not in self.miennes]
        self.items, self.miennes = items, miennes
        self.reste = [x for x in self.reste if x in items or x in miennes]
        if not self.reste:
            self.reste = random.sample(items, len(items))

    def tire(self):
        if self.a_venir:
            return self.a_venir.pop(random.randrange(len(self.a_venir)))
        if not self.reste:
            tout = self.items + self.miennes
            self.reste = random.sample(tout, len(tout))
        return self.reste.pop()


class Joueur:
    def __init__(self, pid, i, nom):
        self.pid, self.i, self.nom = pid, i, nom
        self.couleur = COULEURS[i]
        self.score, self.gain = 0, 0
        self.vire = False
        self.revient()
        self.vue, self.fini, self.rep, self.check = {}, True, None, None
        self.quand = 0
        self.stats = {}
        self.bot, self.bvue, self.bt, self.bn = False, None, 0, 0  # faux joueur du mode test

    @property
    def dort(self):
        """Téléphone fermé, verrouillé ou hors du Wi-Fi."""
        return self.vire or not self.bot and (self.parti or time.time() - self.vu > DODO)

    @property
    def la(self):
        """Le jeu compte sur lui : réveillé, ou endormi depuis peu."""
        return not self.vire and (not self.dort or self.patience > 0)

    def revient(self):
        self.vu, self.parti, self.patience = time.time(), False, PATIENCE

    def id(self):
        return {"i": self.i, "txt": self.nom, "nom": self.nom, "couleur": self.couleur}

    def pub(self):
        return {"i": self.i, "nom": self.nom, "couleur": self.couleur, "score": self.score,
                "gain": self.gain, "dort": bool(self.dort), "fini": self.fini}

    def stat(self, k, n=1):
        self.stats[k] = self.stats.get(k, 0) + n


class Partie:
    def __init__(self):
        self.version = 1
        self.compteur = 0
        self.joueurs = {}
        self.jeu = None  # nom et icône du jeu en cours, affichés en coin
        self.sortis = {}  # retirés en pleine partie : ils peuvent revenir avec leurs points
        self.ecran, self.data = {}, {}
        self.fin, self.duree = None, None
        self.pause, self.passe, self.stop, self.depart = False, False, False, None
        self.live = None
        self.style, self.opts, self.cache = "monstre", {}, False
        self.en_jeu = False
        self.url = ""
        self.test, self.toi, self.auto, self.suite, self.vitesse = False, None, False, None, VITESSE
        self.cartes = cartes.Cartes()
        self.p = {k: Pioche() for k in cartes.CATS}
        self.charge_cartes()

    def charge_cartes(self):
        """Range dans les pioches toutes les cartes allumées."""
        with cond:
            lots = {k: self.cartes.jouables(k) for k in cartes.CATS}
            g, a = lots["gage"], lots["gage_alcool"]
            lots["gage_alcool"] = (g[0] + a[0], g[1] + [x for x in a[1] if x not in g[1]])
            for k, (base, miennes) in lots.items():
                self.p[k].charge(base, miennes)

    def garde(self, lignes):
        off = self.cartes.themes_off()
        return [l for l in lignes if not off & set(cartes.themes_de("", l))] or ["ronfle comme un tracteur"]

    def vide(self, k):
        return not (self.p[k].items or self.p[k].miennes)

    def dispo(self, jeu):
        """Un jeu sans aucune carte allumée est retiré de la partie."""
        besoin = {"bluff": "bluff", "qui": "qui", "dessin": "dessin", "telephone": "dessin", "jamais": "jamais", "punch": "punch",
                  "imposteur": "imposteur", "tribunal": "charge", "confession": "aveu", "encheres": "gage", "prefere": "prefere", "bosnie": "ville"}
        if jeu == "bouchon":
            return self.cartes.theme("alcool")
        if jeu == "bosnie" and not self.cartes.theme("bosnie") and not self.p["ville"].miennes:
            return False
        return jeu not in besoin or not self.vide(besoin[jeu])

    def tire(self, k, sauf=None):
        """Tire une carte et remplace {A} par un prénom."""
        noms = [j.nom for j in self.actifs() if j is not sauf]
        nom = random.choice(noms) if noms else "quelqu'un"
        c = self.p[k].tire()
        if isinstance(c, str):
            return c.replace("{A}", nom)
        return tuple(x.replace("{A}", nom) if isinstance(x, str) else x for x in c)

    # ---------- mode test : des Bleebots répondent à la place des potes ----------
    def ajoute_robots(self):
        with cond:
            if not (self.toi and self.toi.pid in self.joueurs):
                self.toi = self.nouveau("Toi")
            for nom in ("Bleebot Bip", "Bleebot Vis", "Bleebot Pop"):
                if self.toi and all(j.nom != nom for j in self.joueurs.values()):
                    b = self.nouveau(nom)
                    if b:
                        b.bot = True

    def robots(self):
        dodo = None
        while True:
            time.sleep(.12)
            with cond:
                d = [j.i for j in self.joueurs.values() if j.dort]
                if d != dodo:  # quelqu'un s'endort ou se réveille : l'écran doit le savoir
                    dodo = d
                    self.bump()
                if self.test and self.en_jeu and not self.pause:
                    for j in list(self.joueurs.values()):
                        if (j.bot or (self.auto and j is self.toi)) and not j.fini:
                            try:
                                self.joue_robot(j)
                            except ValueError:
                                pass  # réponse refusée : il retente
                            except Exception:
                                traceback.print_exc()
                                j.bt = time.time() + 3

    def joue_robot(self, j):
        w, now, v = j.vue, time.time(), self.vitesse
        t, h = w["type"], random.uniform
        if j.bvue != w["id"]:
            d = {"pret": h(.6, 1.6), "bouton": h(3, 15), "patate": h(.6, 2), "tape": h(.4, 1), "pas": h(.4, 1), "chrono": w.get("cible", 0) + h(-1.5, 1.5) + .5,
                 "reflexe": (w["etapes"][-1]["t"] / 1000 if t == "reflexe" else 0) + h(.2, .7), "texte": h(3, 7), "dessin": h(5, 9)}.get(t, h(1.5, 4.5))
            j.bvue, j.bt, j.bn = w["id"], now + d / v, 0
        if now < j.bt:
            return
        if t in ("patate", "bouton"):
            if self.live:
                j.bt = now + h(.6, 2) / v
                self.live(j, random.choice(w["options"])["i"] if t == "patate" else 1)
                self.bump()
            return
        if t in ("tape", "pas"):  # avance petit à petit
            maxi = w.get("but", 70 + j.i * 7)
            j.bn += random.randint(0, 2) * v
            if j.bn < maxi:
                if self.live:
                    self.live(j, j.bn)
                    self.bump()
                return
        choix = [k for k, o in enumerate(w.get("options", [])) if not o.get("non")]
        rep = {
            "texte": lambda: random.choice(contenu.REPLIQUES)[:w.get("max", 70)], "choix": lambda: random.choice(choix), "dessin": gribouille,
            "tape": lambda: 70 + j.i * 7, "pas": lambda: h(6, 14), "chrono": lambda: max(1, w["cible"] + h(-1.5, 1.5)),
            "reflexe": lambda: random.choice([-1] + [h(210, 600) for _ in range(6)]),
            "mise": lambda: random.choice([{"c": None}] + [{"c": o["i"], "m": random.choice((50, 100, 200, 400))} for o in w["options"]]),
        }.get(t, lambda: 1)
        self.repond(j, w["id"], rep())

    # ---------- outils de base (appelés par le fil du jeu) ----------
    def bump(self):
        self.version += 1
        cond.notify_all()

    def nid(self):
        self.compteur += 1
        return self.compteur

    def actifs(self):
        with cond:
            return [j for j in self.joueurs.values() if j.la]

    @staticmethod
    def prets(js, mini=1):
        """Les réveillés, pour les rôles où un absent bloquerait tout le monde."""
        eveilles = [j for j in js if not j.dort]
        return eveilles if len(eveilles) >= mini else list(js)

    def patiente(self, js):
        """Test pour boucle() : vrai quand tous ont fini. Un endormi n'est attendu qu'un moment."""
        avant = [time.time()]

        def test():
            now = time.time()
            dt, avant[0] = now - avant[0], now
            for j in js:
                if j.dort and not j.fini and not self.pause:
                    j.patience -= dt * self.vitesse
            return all(j.fini or not j.la for j in js)
        return test

    def montre(self, type_, **kw):
        with cond:
            self.ecran = dict(kw, id=self.nid(), type=type_, style=self.style)
            self.data, self.fin, self.duree = {}, None, None
            self.bump()

    def attente(self, txt="Regarde l'écran", sauf=()):
        with cond:
            for j in self.joueurs.values():
                if j not in sauf:
                    self.vue(j, {"type": "attente", "txt": txt})
                    j.fini = True
            self.bump()

    def vue(self, j, v, check=None):
        j.vue = dict(v, id=self.nid(), style=self.style)
        j.check, j.rep, j.fini = check, None, False

    def boucle(self, secs, test, cache=False):
        """Attend que test() soit vrai, la fin du temps, ou « passer »."""
        secs = secs / self.vitesse
        with cond:
            self.passe, self.cache = False, cache
            self.fin, self.duree = time.time() + secs, secs
            self.bump()
            avant = time.time()
            while True:
                if self.stop:
                    raise Stop()
                if self.passe or test():
                    break
                now = time.time()
                if self.pause:
                    self.fin += now - avant
                avant = now
                if now >= self.fin:
                    break
                cond.wait(min(0.25, max(0.01, self.fin - now)))
            self.passe = False
            self.fin = None
            self.bump()

    def dors(self, secs):
        self.boucle(secs, lambda: False)

    def collecte(self, vues, secs, attente="Regarde l'écran", test=None):
        """vues : {joueur: (vue, check)}. Renvoie {joueur: réponse}."""
        self.attente(attente, sauf=vues)
        with cond:
            for j, (v, check) in vues.items():
                self.vue(j, v, check)
            self.bump()
        self.boucle(secs, test or self.patiente(vues))
        with cond:
            rep = {j: j.rep for j in vues if j.rep is not None}
        self.attente()
        return rep

    def points(self, j, n):
        with cond:
            j.score += n
            j.gain += n

    # ---------- vues téléphone ----------
    @staticmethod
    def v_texte(titre, max_=70, place="Ta réponse…", interdit=None):
        def check(a):
            a = nettoie(a, max_)
            if not a:
                raise ValueError("Écris un truc, même nul.")
            if interdit and norm(a) == norm(interdit):
                raise ValueError("Tu as trouvé la vraie réponse ! Invente une fausse piste.")
            return a
        return {"type": "texte", "titre": titre, "max": max_, "place": place}, check

    @staticmethod
    def v_choix(titre, options, bloque=()):
        opts = [dict(o) if isinstance(o, dict) else {"txt": o} for o in options]
        for k in bloque:
            opts[k]["non"] = True

        def check(a):
            a = int(a)
            if not 0 <= a < len(opts) or opts[a].get("non"):
                raise ValueError("Choix impossible.")
            return a
        return {"type": "choix", "titre": titre, "options": opts}, check

    @staticmethod
    def v_nombre(type_, maxi, **kw):
        def check(a):
            a = float(a)
            if not -1 <= a <= maxi:
                raise ValueError("Valeur bizarre.")
            return a
        return dict(kw, type=type_), check

    @staticmethod
    def v_dessin(titre):
        def check(a):
            out, total = [], 0
            for t in list(a)[:600]:
                pts = [max(0, min(400, int(x))) for x in t["p"]]
                total += len(pts)
                if total > 40000:
                    break
                out.append({"c": max(0, min(5, int(t["c"]))), "w": max(1, min(30, int(t["w"]))), "p": pts})
            if not out:
                raise ValueError("C'est vide. Même un trait, ça compte.")
            return out
        return {"type": "dessin", "titre": titre}, check

    # ---------- déroulé ----------
    def titre(self, nom, regle, style, ic, mini=False):
        self.style, self.jeu = style, {"nom": nom, "ic": ic}
        self.attente(nom)
        r = contenu.REGLES.get(nom)
        if not r:
            self.montre("titre", nom=nom, regle=regle, ic=ic)
            self.dors(5)
            return
        etapes = [{"ic": k, "txt": t.replace("{r}", regle)} for k, t in r["etapes"]]
        gage = r.get("gage") if self.opts.get("gages") else None
        self.montre("regles", nom=nom, ic=ic, etapes=etapes, gage=gage, mini=mini)
        with cond:
            js = [j for j in self.joueurs.values() if j.la]
            for j in js:
                self.vue(j, {"type": "pret", "nom": nom, "etapes": etapes, "gage": gage}, lambda a: 1)
            self.bump()
        # part quand tous les présents sont prêts, ou avec Espace
        tous = self.patiente(js)
        self.boucle(7200, lambda: tous() and (any(j.fini for j in js) or not any(j.la for j in js)), cache=True)
        self.attends_monde()
        self.attente("C'est parti !")

    def scores(self):
        self.style, self.jeu = "bistrot", None
        self.attente()
        self.montre("scores", alcool=bool(self.opts.get("alcool")))
        self.dors(8)
        with cond:
            for j in self.joueurs.values():
                j.gain = 0

    def lance(self, opts):
        """Une partie complète."""
        with cond:
            for pid in [p for p, j in self.joueurs.items() if j.dort and time.time() - j.vu > 600]:
                del self.joueurs[pid]
            for j in self.joueurs.values():
                j.score, j.gain, j.stats = 0, 0, {}
        self.opts = opts = dict(opts)
        opts["gages"] = bool(opts.get("gages")) and not self.vide("gage_alcool" if opts.get("alcool") else "gage")
        if opts.get("cmd") == "test":
            return self.lance_test(opts)
        jeux = [k for k in (opts.get("jeux") or GRANDS) if k in GRANDS and self.dispo(k)]
        if not opts.get("gages"):
            jeux = [k for k in jeux if k != "encheres"]
        jeux = jeux or ["redflag"]  # le seul qui marche sans aucune carte
        n = max(1, min(12, int(opts.get("manches", 4))))
        ordre = []
        while len(ordre) < n:
            lot = random.sample(jeux, len(jeux))
            if ordre and lot[0] == ordre[-1] and len(lot) > 1:
                lot.reverse()
            ordre += lot
        self.minis = [k for k in opts.get("minis", MINIS) if k in MINIS and self.dispo(k)]
        minis = Pioche(self.minis)
        predictions = self.predictions_debut() if opts.get("predictions") else []
        for k in ordre[:n]:
            self.attends_monde()
            GRANDS[k][1](self)
            self.scores()
            if self.minis:
                self.attends_monde()
                self.mini(minis.tire())
        if predictions:
            self.predictions_fin(predictions)
        self.final()

    def mini(self, k, roue=True):
        if roue:
            self.roue(k)
        perdant = MINIS[k][1](self)
        if self.opts.get("gages") and perdant:
            self.gage(perdant, self.opts.get("alcool"))
        self.scores()

    def lance_test(self, opts):
        """Un jeu au choix, ou tous à la suite, avec des faux joueurs."""
        k = opts.get("jeu")
        self.minis = list(MINIS)
        if k == "tout":
            preds = self.predictions_debut()
            for g in GRANDS:
                if self.dispo(g):
                    GRANDS[g][1](self)
                    self.scores()
            for x in MINIS:
                if self.dispo(x):
                    self.mini(x)
            self.predictions_fin(preds)
            self.final()
        elif k == "predictions":
            self.predictions_fin(self.predictions_debut())
        elif k in GRANDS:
            GRANDS[k][1](self)
            self.scores()
        else:
            self.mini(k, False)

    def attends_monde(self):
        while len(self.actifs()) < 3:
            self.attente("On attend du monde…")
            self.montre("message", txt="Il faut au moins 3 joueurs connectés",
                        sous="Rouvrez la page.", qr=True)
            self.boucle(3600, lambda: len([j for j in self.joueurs.values() if j.la]) >= 3)

    def roue(self, choisi):
        self.style = "foraine"
        j = random.choice(self.prets(self.actifs()))
        self.montre("roue", ics=self.minis, gagnant=self.minis.index(choisi), qui=j.id())
        self.collecte({j: ({"type": "lance"}, lambda a: 1)}, 12, "Au tour de " + j.nom)
        with cond:
            self.data = {"go": True}
            self.bump()
        self.dors(5.5)

    def predictions_debut(self):
        self.titre("Prédictions", "", "tarot", "boule")
        js = random.sample(self.actifs(), len(self.actifs()))
        self.montre("consigne", ic="boule", titre="Les prédictions " + cartes.ANNEE,
                    sous="")
        cible = {j: js[(k + 1) % len(js)] for k, j in enumerate(js)}
        r = self.collecte({j: self.v_texte("En " + cartes.ANNEE + ", " + cible[j].nom + "…", 110, "va enfin…") for j in js}, 90)
        return [(j, cible[j], t) for j, t in r.items()]

    def predictions_fin(self, preds):
        self.titre("Les prédictions " + cartes.ANNEE, "", "tarot", "boule")
        for _, c, t in preds:
            self.montre("message", txt="En " + cartes.ANNEE + ", " + c.nom + "…", sous=t, qui=c.id())
            self.dors(7)
        if len(preds) < 2:
            return
        lignes = [c.nom + " : " + t for _, c, t in preds]
        self.montre("options", titre="La meilleure prédiction ?", options=lignes)
        r = self.collecte({j: self.v_choix("Ta préférée ?", lignes,
                                           [k for k, p in enumerate(preds) if p[0] is j])
                           for j in self.actifs()}, 40)
        votes = [[v.nom for v, a in r.items() if a == k] for k in range(len(preds))]
        for k, (j, _, _t) in enumerate(preds):
            self.points(j, 100 * len(votes[k]))
        self.montre("reveal", titre="La meilleure prédiction ?", lignes=[
            {"txt": lignes[k], "de": preds[k][0].nom, "votes": votes[k]} for k in range(len(preds))])
        self.dors(12)

    def gage(self, j, alcool, txt=None):
        txt = txt or self.tire("gage_alcool" if alcool else "gage", j)
        self.style = "bistrot"
        if j.dort:
            self.attente("Réveillez " + j.nom + " !")
            self.montre("message", txt="Réveillez " + j.nom + " !", sous="Sinon le gage change de victime", qui=j.id(), dort=True)
            self.boucle(PATIENCE, lambda: j.vire or not j.dort)
            if j.dort:
                autres = [x for x in self.actifs() if not x.dort]
                if not autres:
                    return
                j = random.choice(autres)
        self.montre("gage", qui=j.id(), txt=txt)
        # il fait son gage, son téléphone a le droit de se verrouiller
        r = self.collecte({j: self.v_choix(txt, ["C'est fait, +100", "Je me dégonfle, −100"])}, 150,
                          j.nom + " a un gage. Savoure.", lambda: j.fini or j.vire)
        if j not in r:
            return
        if r[j] == 0:
            self.points(j, 100)
            j.stat("gages")
        else:
            self.points(j, -100)
            j.stat("degonfle")
        self.montre("message", txt=("Respect, " if r[j] == 0 else "Quelle déception, ") + j.nom,
                    sous="+100" if r[j] == 0 else "−100",
                    qui=j.id(), triste=r[j] != 0)
        self.dors(4)

    def final(self):
        with cond:
            js = list(self.joueurs.values())
        prix = []
        for cle, nom, quoi in [
            ("piege", "Mytho en chef", "{} personne(s) piégée(s)"),
            ("pigeon", "Pigeon de l'année", "tombé·e {} fois dans le panneau"),
            ("cite", "Casier judiciaire", "désigné·e {} fois par le groupe"),
            ("vol", "Raclure officielle", "{} vol(s) de points"),
            ("degonfle", "Grande dégonfle", "{} gage(s) refusé(s)"),
            ("gages", "Aucune dignité", "{} gage(s) accompli(s)"),
        ]:
            m = max([j.stats.get(cle, 0) for j in js] or [0])
            if m:
                g = [j.nom for j in js if j.stats.get(cle, 0) == m]
                prix.append({"prix": nom, "nom": " et ".join(g), "quoi": quoi.format(m)})
        self.style = "monstre"
        self.attente("C'est fini !")
        self.montre("final", prix=prix)
        while True:  # jusqu'au bouton « Nouvelle partie »
            self.boucle(3600, lambda: False)

    # ---------- moteur commun du bluff ----------
    def tour_bluff(self, titre, vrai, faux, votants, bloque_auteur=True, **ecran):
        """faux : {joueur: texte}. Renvoie les joueurs qui ont trouvé la vraie réponse."""
        opts = [{"txt": vrai, "auteurs": [], "vrai": True}]
        for j, t in faux.items():
            deja = next((o for o in opts if norm(o["txt"]) == norm(t)), None)
            if deja:
                deja["auteurs"].append(j)
            else:
                opts.append({"txt": t, "auteurs": [j], "vrai": False})
        random.shuffle(opts)
        textes = [o["txt"] for o in opts]
        self.montre("options", titre=titre, options=textes, **ecran)
        r = self.collecte({j: self.v_choix("La vraie réponse ?", textes,
                                           [k for k, o in enumerate(opts) if j in o["auteurs"]])
                           for j in votants}, 35)
        lignes, trouve = [], []
        for k, o in enumerate(opts):
            v = [j for j, a in r.items() if a == k]
            if o["vrai"]:
                trouve = v
                for j in v:
                    self.points(j, 200)
            else:
                for j in v:
                    j.stat("pigeon")
                for a in o["auteurs"]:
                    self.points(a, 100 * len(v))
                    a.stat("piege", len(v))
            lignes.append({"txt": o["txt"], "de": " + ".join(a.nom for a in o["auteurs"]),
                           "votes": [j.nom for j in v], "vrai": o["vrai"]})
        lignes.sort(key=lambda x: (x["vrai"], len(x["votes"])))
        self.montre("reveal", titre=titre, lignes=lignes, **ecran)
        self.dors(6 + 1.5 * len(lignes))
        return trouve

    # ---------- grosses manches ----------
    def j_bluff(self):
        self.titre("Le Bluff", "Invente un mensonge. Trouve la vérité.", "monstre", "nez")
        for n in range(3):
            self.attends_monde()
            q, vrai = self.tire("bluff")
            js = self.actifs()
            self.montre("consigne", titre=q, sous="", num="%d/3" % (n + 1))
            faux = self.collecte({j: self.v_texte(q, 50, "Ton mensonge…", vrai) for j in js}, 70)
            self.tour_bluff(q, vrai, faux, js)

    def j_dessin(self):
        self.titre("Dessin pourri", "Dessine, puis invente de faux titres.", "cahier", "crayon")
        js = self.actifs()
        sujets = {j: self.tire("dessin") for j in js}
        self.montre("consigne", titre="À vos crayons !", sous="", ic="crayon")
        dessins = self.collecte({j: self.v_dessin(sujets[j]) for j in js}, 100)
        for artiste, d in dessins.items():
            autres = [j for j in self.actifs() if j is not artiste]
            t = "Chef-d'œuvre signé " + artiste.nom
            self.montre("consigne", titre=t, sous="", dessin=d)
            faux = self.collecte({j: self.v_texte("Quel titre pour ce dessin ?", 60, "Ton faux titre…", sujets[artiste])
                                  for j in autres}, 50, "Assume ton œuvre")
            trouve = self.tour_bluff(t, sujets[artiste], faux, autres, dessin=d)
            self.points(artiste, 50 * len(trouve))

    def j_qui(self):
        self.titre("Qui de nous…", "Vote comme la majorité.", "monstre", "doigt")
        for n in range(5):
            self.attends_monde()
            js = self.actifs()
            q = "Qui de nous " + self.tire("qui")
            self.montre("consigne", titre=q, sous="", num="%d/5" % (n + 1))
            r = self.collecte({j: self.v_choix(q, [x.id() for x in js]) for j in js}, 30)
            c = [sum(1 for a in r.values() if a == k) for k in range(len(js))]
            m = max(c)
            for j, a in r.items():
                if c[a] == m and m > 1:
                    self.points(j, 100)
            for k, x in enumerate(js):
                if m and c[k] == m:
                    x.stat("cite")
            self.montre("barres", titre=q, lignes=sorted(
                [dict(x.id(), n=c[k]) for k, x in enumerate(js)], key=lambda l: -l["n"]))
            self.dors(8)

    def j_jamais(self):
        self.titre("Je n'ai jamais", "100 % anonyme.", "tarot", "diable")
        for n in range(4):
            self.attends_monde()
            js = self.actifs()
            q = "Je n'ai jamais " + self.tire("jamais")
            self.montre("consigne", titre=q, sous="", num="%d/4" % (n + 1))
            r = self.collecte({j: self.v_choix(q, [{"txt": "Coupable", "ic": "diable"}, {"txt": "Innocent", "ic": "ange"}]) for j in js}, 25)
            vrai = sum(1 for a in r.values() if a == 0)
            total = len(r)
            if not total:
                continue
            self.montre("consigne", titre=q, sous="Combien l'ont déjà fait ?", num="%d/4" % (n + 1))
            g = self.collecte({j: self.v_choix("Combien l'ont déjà fait, sur %d ?" % total,
                                               [str(k) for k in range(total + 1)]) for j in js}, 25)
            bons = [j for j, a in g.items() if a == vrai]
            for j, a in g.items():
                self.points(j, 200 if a == vrai else 50 if abs(a - vrai) == 1 else 0)
            self.montre("chiffre", titre=q, n=vrai, total=total,
                        sous=("Bien vu : " + ", ".join(j.nom for j in bons)) if bons else "Personne n'a trouvé")
            self.dors(8)

    def j_imposteur(self):
        self.titre("L'Imposteur", "Une personne n'a pas le mot. Un indice chacun, à l'oral.", "polar", "loupe")
        for n in range(2):
            self.attends_monde()
            js = random.sample(self.actifs(), len(self.actifs()))
            if len(js) < 3:
                return
            imp = random.choice(self.prets(js))
            theme, mots = self.tire("imposteur")
            mot = random.choice(mots)
            with cond:
                for j in self.joueurs.values():
                    if j is imp:
                        v = {"type": "secret", "txt": "IMPOSTEUR", "sous": "Thème : " + theme}
                    elif j in js:
                        v = {"type": "secret", "txt": mot, "sous": "Thème : " + theme}
                    else:
                        v = {"type": "attente", "txt": "Tu joues au prochain tour"}
                    self.vue(j, v)
                    j.fini = True
            self.montre("ordre", titre="Un mot d'indice chacun, deux tours", sous="Thème : " + theme,
                        noms=[j.id() for j in js])
            self.boucle(120, lambda: imp.vire)
            if imp.vire:
                self.montre("message", txt="L'imposteur a filé : " + imp.nom, qui=imp.id(), dort=True, sous="Le mot : " + mot)
                self.dors(6)
                continue
            opts = [j.id() for j in js]
            self.montre("consigne", ic="loupe", titre="Qui est l'imposteur ?", sous="")
            r = self.collecte({j: self.v_choix("Qui est l'imposteur ?", opts, [k]) for k, j in enumerate(js)}, 45)
            c = [sum(1 for a in r.values() if a == k) for k in range(len(js))]
            k = js.index(imp)
            pris = c[k] > 0 and c[k] == max(c) and c.count(max(c)) == 1
            for j, a in r.items():
                if a == k:
                    self.points(j, 150)
            if pris:
                self.montre("message", txt="Démasqué : " + imp.nom, qui=imp.id(), triste=True, sous="Dernière chance : trouver le mot")
                o = random.sample(mots, len(mots))
                g = self.collecte({imp: self.v_choix("C'était quoi, le mot ?", o)}, 20, imp.nom + " cherche le mot")
                ok = imp in g and o[g[imp]] == mot
                if ok:
                    self.points(imp, 200)
                fin = "Retrouvé : +200" if ok else ""
            else:
                self.points(imp, 350)
                imp.stat("piege", len(js) - 1 - c[k])
                fin = "+350"
            self.montre("message", txt="L'imposteur : " + imp.nom, qui=imp.id(), sous="Le mot : %s. %s" % (mot, fin))
            self.dors(8)

    def j_punch(self):
        self.titre("Punchlines", "", "comics", "bouche")
        js = random.sample(self.actifs(), len(self.actifs()))
        if len(js) < 3:
            return
        duels = []
        for k in range(len(js)):
            a, b = js[k], js[(k + 1) % len(js)]
            tiers = random.choice([j for j in js if j not in (a, b)])
            duels.append((self.p["punch"].tire().replace("{A}", tiers.nom), a, b, {}))
        for tour in range(2):
            self.montre("consigne", titre="Complétez vos phrases", sous="", num="%d/2" % (tour + 1))
            vues, qui = {}, {}
            for d in duels:
                j = d[1 + tour]
                vues[j], qui[j] = self.v_texte(d[0], 90, "Ta punchline…"), d
            for j, t in self.collecte(vues, 75).items():
                qui[j][3][j] = t
        for q, a, b, rep in duels:
            if not rep:
                continue
            cotes = random.sample([a, b], 2)
            txt = [rep.get(j) or ("Zzz… zzz…" if j.dort else "(silence gênant)") for j in cotes]
            self.montre("duel", titre=q, options=txt)
            r = self.collecte({j: self.v_choix(q, txt) for j in self.actifs() if j not in (a, b)}, 25, "Les autres votent")
            lignes = []
            for k, j in enumerate(cotes):
                v = [x.nom for x, c in r.items() if c == k]
                if j in rep:
                    self.points(j, 100 * len(v) + (100 if len(v) > 1 and len(v) == len(r) else 0))
                lignes.append({"txt": txt[k], "de": j.nom, "votes": v})
            self.montre("duel", titre=q, options=txt, lignes=lignes)
            self.dors(7)

    def j_tribunal(self):
        self.titre("Le Tribunal", "L'avocat a 40 secondes. Le groupe juge.", "polar", "marteau")
        for n in range(2):
            self.style = "polar"
            self.attends_monde()
            js = self.actifs()
            acc, avo = random.sample(self.prets(js, 2), 2)
            q = acc.nom + " est accusé·e " + self.tire("charge")
            self.attente("Avocat : " + avo.nom, sauf=(avo,))
            with cond:
                self.vue(avo, {"type": "secret", "txt": "Défends " + acc.nom, "sous": ""})
                avo.fini = True
            self.montre("consigne", titre=q, sous="Avocat : " + avo.nom, qui=acc.id(), cage=True, num="%d/2" % (n + 1))
            self.dors(45)
            peines = ["Innocent", "Coupable : −150"] + (["Coupable : un gage"] if self.opts.get("gages") else [])
            self.montre("consigne", titre="Verdict ?", sous="", ic="marteau")
            r = self.collecte({j: self.v_choix("Verdict ?", peines) for j in js if j is not acc}, 25, "On décide de ton sort")
            c = [sum(1 for a in r.values() if a == k) for k in range(len(peines))]
            v = c.index(max(c))  # à égalité, le doute profite à l'accusé
            for j, a in r.items():
                if a == v:
                    self.points(j, 50)
            if v == 0:
                self.points(acc, 150)
                if avo.nom != acc.nom:
                    self.points(avo, 150)
            elif v == 1:
                self.points(acc, -150)
            self.montre("message", txt=acc.nom + (" est innocent·e" if v == 0 else " est coupable"),
                        sous=["+150 pour l'accusé et l'avocat", "−150", "Un gage"][v], qui=acc.id(), cage=v > 0, triste=v > 0)
            self.dors(6)
            if v == 2:
                self.gage(acc, self.opts.get("alcool"))

    def j_telephone(self):
        self.titre("Téléphone dessiné", "Phrase, dessin, phrase, dessin.", "cahier", "boite")
        js = random.sample(self.actifs(), len(self.actifs()))
        n, tours = len(js), min(len(js), 4)
        chaines = [[] for _ in js]
        rate = [{"c": 1, "w": 12, "p": [140, 130, 160, 80, 230, 70, 260, 130, 200, 190, 200, 240]}, {"c": 1, "w": 16, "p": [200, 310]}]
        for t in range(tours):
            dessin = t % 2 == 1
            self.montre("consigne", titre="Dessinez !" if dessin else "Une phrase débile" if t == 0 else "C'est quoi, ce truc ?",
                        sous="", ic="crayon" if dessin else "boite", num="%d/%d" % (t + 1, tours))
            vues, ou = {}, {}
            for k, ch in enumerate(chaines):
                j = js[(k + t) % n]
                ou[j] = k
                if dessin:
                    vues[j] = self.v_dessin(ch[-1]["txt"])
                else:
                    vues[j] = self.v_texte("Écris une phrase débile" if t == 0 else "Décris ce dessin", 70, "Un truc à dessiner…")
                    if t:
                        vues[j][0]["dessin"] = ch[-1]["dessin"]
            r = self.collecte(vues, 85 if dessin else 45)
            for j, k in ou.items():
                if dessin:
                    chaines[k].append({"de": j, "dessin": r.get(j, rate)})
                else:
                    chaines[k].append({"de": j, "txt": r.get(j) or "un chat qui a tout vu"})
        for ch in chaines:
            for e in ch:
                if "dessin" in e:
                    self.montre("consigne", titre=e["de"].nom + " dessine", sous="", dessin=e["dessin"])
                else:
                    self.montre("message", txt="« " + e["txt"] + " »", sous=e["de"].nom, qui=e["de"].id())
                self.dors(5)
        opts = [ch[0]["txt"] for ch in chaines]
        self.montre("options", titre="Le plus beau massacre ?", options=opts)
        r = self.collecte({j: self.v_choix("Le plus beau massacre ?", opts) for j in self.actifs()}, 25)
        for a in r.values():
            for e in chaines[a]:
                self.points(e["de"], 50)
        self.montre("reveal", titre="Le plus beau massacre ?", lignes=sorted(
            [{"txt": opts[k], "de": " + ".join(dict.fromkeys(e["de"].nom for e in ch)), "votes": [j.nom for j, a in r.items() if a == k]}
             for k, ch in enumerate(chaines)], key=lambda x: len(x["votes"])))
        self.dors(9)

    def j_redflag(self):
        self.titre("Red Flag", "Vends le rencard parfait. Ton voisin le sabote.", "love", "drapeau")
        passes = []
        for n in range(2):
            self.attends_monde()
            seul = random.choice(self.prets([j for j in self.actifs() if j not in passes]))
            passes.append(seul)
            autres = [j for j in random.sample(self.actifs(), len(self.actifs())) if j is not seul]
            if len(autres) < 2:
                return
            num = "%d/2" % (n + 1)
            self.montre("consigne", titre=seul.nom + " cherche l'amour", sous="", qui=seul.id(), num=num)
            q = self.collecte({j: self.v_texte("Le rencard parfait pour " + seul.nom, 70, "Canon, riche, et…") for j in autres}, 50, "On te cherche quelqu'un")
            q = {j: q.get(j) or random.choice(self.garde(contenu.QUALITES)) for j in autres}
            self.montre("consigne", titre="Sabotez !", sous="", ic="drapeau", num=num)
            cible = {j: autres[(k + 1) % len(autres)] for k, j in enumerate(autres)}
            d = self.collecte({j: self.v_texte(q[cible[j]] + ", mais…", 70, "…") for j in autres}, 50, "On te cherche quelqu'un")
            offres = [(v, sab, q[v], d.get(sab) or random.choice(self.garde(contenu.DEFAUTS))) for sab, v in cible.items()]
            random.shuffle(offres)
            txt = [a + ", mais " + b for _, _, a, b in offres]
            self.montre("options", titre=seul.nom + " part avec qui ?", options=txt)
            r = self.collecte({seul: self.v_choix("Tu pars avec qui ?", txt)}, 50, seul.nom + " hésite")
            k = r.get(seul, -1)
            if k < 0 and seul.dort:  # le groupe choisit à sa place
                self.montre("options", titre=seul.nom + " dort. Choisissez !", options=txt)
                r = self.collecte({j: self.v_choix(seul.nom + " part avec qui ?", txt, [i for i, o in enumerate(offres) if o[0] is j])
                                   for j in autres}, 25)
                voix = [sum(1 for a in r.values() if a == i) for i in range(len(txt))]
                k = random.choice([i for i, v in enumerate(voix) if v == max(voix)])
            for i, (v, sab, _, _) in enumerate(offres):
                self.points(v if i == k else sab, 200 if i == k else 50)
            self.montre("reveal", titre=seul.nom + " part avec…", lignes=sorted(
                [{"txt": txt[i], "de": v.nom + ", saboté par " + sab.nom, "votes": None, "vrai": i == k, "label": "L'élu·e, +200"}
                 for i, (v, sab, _, _) in enumerate(offres)], key=lambda x: x["vrai"]))
            self.dors(6 + 1.5 * len(offres))

    def j_confession(self):
        self.titre("Qui a écrit ça ?", "Avoue. Puis démasque les autres.", "tarot", "lettre")
        q = self.tire("aveu")
        js = self.actifs()
        self.montre("consigne", titre=q, sous="", ic="lettre")
        r = self.collecte({j: self.v_texte(q, 110, "Sans donner ton nom…") for j in js}, 80)
        for auteur, txt in random.sample(list(r.items()), len(r)):
            self.montre("consigne", titre="« " + txt + " »", sous="")
            opts = [x.id() for x in js]
            # l'auteur vote aussi, sinon son téléphone le trahit
            g = self.collecte({j: self.v_choix("C'est toi. Fais semblant." if j is auteur else "C'est qui ?", opts) for j in self.actifs()}, 25)
            g.pop(auteur, None)
            bons = [j for j, a in g.items() if js[a] is auteur]
            for j in bons:
                self.points(j, 100)
            self.points(auteur, 50 * (len(g) - len(bons)))
            self.montre("message", txt="C'était " + auteur.nom, sous="Démasqué·e par " + ", ".join(j.nom for j in bons) if bons else "Personne n'a trouvé",
                        qui=auteur.id(), triste=bool(bons))
            self.dors(5)

    def j_encheres(self):
        self.titre("Les Enchères de la honte", "Mise pour refiler le gage. Plus tu mises, plus tu risques de le prendre.", "casino", "jetons")
        for n in range(2):
            self.style = "casino"
            self.attends_monde()
            js = self.actifs()
            gage = self.tire("gage_alcool" if self.opts.get("alcool") else "gage")
            self.montre("consigne", titre=gage, sous="Chaque 50 misés : 2 tickets pour ta cible, 1 pour toi.", ic="jetons", num="%d/2" % (n + 1))

            def check(a, moi):
                if a.get("c") is None:
                    return None, 0
                c = next((x for x in js if x.i == int(a["c"])), None)
                if c is None or c is moi or int(a["m"]) not in (50, 100, 200, 400):
                    raise ValueError("Choisis une cible et une mise.")
                return c, int(a["m"])
            r = self.collecte({j: ({"type": "mise", "options": [x.id() for x in js if x is not j]},
                                   lambda a, j=j: check(a, j)) for j in js}, 45)
            tickets = {j: 0 for j in js}
            for j, (c, m) in r.items():
                if c:
                    tickets[c] += m // 25
                    tickets[j] += m // 50
            if not any(tickets.values()):
                tickets = {j: int(j in self.prets(js)) for j in js}
            noms = [j for j in js if tickets[j]]
            v = random.choices(noms, [tickets[j] for j in noms])[0]
            self.montre("tirage", parts=[dict(j.id(), n=tickets[j]) for j in noms], gagnant=noms.index(v), alea=random.uniform(.15, .85))
            self.dors(8)
            lignes = []
            for j in js:
                c, m = r.get(j, (None, 0))
                if j.dort and j not in r and j is not v:
                    lignes.append(dict(j.id(), g=0, val="dodo"))
                    continue
                gain = -50 if not c else -2 * m if j is v else m if c is v else -m
                self.points(j, gain)
                lignes.append(dict(j.id(), g=gain, val=("s'est planqué·e" if not c else "%d sur %s" % (m, c.nom)) + " : " + ("+" if gain > 0 else "−") + str(abs(gain))))
            self.montre("classement", titre=v.nom + " prend le gage", lignes=sorted(lignes, key=lambda x: -x["g"]))
            self.dors(8)
            self.gage(v, self.opts.get("alcool"), gage)

    # ---------- mini-jeux : renvoient le perdant ----------
    def classement(self, titre, res, unite, petit_gagne, js):
        """res : {joueur: valeur}. Points au top 3, renvoie le dernier."""
        absents = [j for j in js if j not in res]
        ordre = sorted(res, key=lambda j: res[j] if petit_gagne else -res[j])
        for j, p in zip(ordre, (200, 100, 50)):
            self.points(j, p)
        lignes = [dict(j.id(), val=unite(res[j])) for j in ordre]
        lignes += [dict(j.id(), val="dodo") for j in absents]
        self.montre("classement", titre=titre, lignes=lignes)
        self.dors(7)
        la = [j for j in absents if not j.dort]
        return random.choice(la) if la else (ordre[-1] if ordre else None)

    def m_bouchon(self):
        self.titre("Fais sauter le bouchon", "Tapote. 10 secondes.", "bistrot", "bouchon", True)
        js = self.actifs()
        n = {j: 0 for j in js}
        self.montre("course", but=120, joueurs=[j.id() for j in js])

        def live(j, a):
            if j in n:
                n[j] = max(n[j], min(250, int(a)))
                self.data = {str(x.i): v for x, v in n.items()}
        self.live = live
        try:
            r = self.collecte({j: self.v_nombre("tape", 1000, secs=10) for j in js}, 18)
        finally:
            self.live = None
        for j, a in r.items():
            n[j] = max(n[j], min(250, int(a)))
        return self.classement("Le bouchon a parlé", {j: v for j, v in n.items() if v}, lambda v: "%d coups" % v, False, js)

    def m_reflexe(self):
        self.titre("Réflexe", "N'appuie que sur MAINTENANT.", "arcade", "reflexe", True)
        js = self.actifs()
        pieges = random.sample((["BOSNIE"] if self.cartes.theme("bosnie") else []) + ["PRESQUE", "MAINTENON", "VAS-Y PAS", "TOUT DE SUITE… NON", "TON EX T'ÉCRIT"], 3)
        t, etapes = 2000, []
        for p in pieges[:random.randint(1, 3)]:
            etapes.append({"t": t, "txt": p})
            etapes.append({"t": t + 900, "txt": "Attends…"})
            t += random.randint(1600, 3200)
        etapes.append({"t": t, "txt": "MAINTENANT", "go": True})
        self.montre("consigne", titre="Les yeux sur ton téléphone", sous="")
        r = self.collecte({j: self.v_nombre("reflexe", 3000, etapes=etapes) for j in js}, t / 1000 + 8)
        return self.classement("Réflexe", {j: 9999 if a < 0 else a for j, a in r.items()},
                               lambda v: "trop tôt !" if v == 9999 else "%d ms" % v, True, js)

    def m_chrono(self):
        cible = random.randint(6, 13)
        self.titre("Chrono aveugle", "%d secondes pile" % cible, "foraine", "chrono", True)
        js = self.actifs()
        self.montre("consigne", titre="%d secondes" % cible, sous="")
        r = self.collecte({j: self.v_nombre("chrono", 60, cible=cible) for j in js}, 32)
        return self.classement("Il fallait %d secondes" % cible, {j: round(abs(a - cible), 2) for j, a in r.items()},
                               lambda v: "à %.2f s" % v, True, js)

    def m_patate(self):
        self.titre("Patate chaude", "", "arcade", "patate", True)
        js = self.actifs()
        etat = {"qui": random.choice(self.prets(js))}

        def donne(j, de=None):
            etat["qui"] = j
            autres = self.prets([y for y in js if y is not j])
            for x in js:
                if x is j:
                    self.vue(x, {"type": "patate", "options": [
                        y.id()
                        for y in autres if y is not de or len(autres) < 3]})
                elif x is de or x.vue.get("type") != "attente":
                    self.vue(x, {"type": "attente", "txt": "Ouf. Pas toi."})
                    x.fini = True
            self.data = {"qui": j.id()}

        def live(j, a):
            cible = next((x for x in js if x.i == int(a)), None)
            if j is etat["qui"] and cible and any(o["i"] == cible.i for o in j.vue.get("options", [])):
                donne(cible, j)

        def saute():
            j = etat["qui"]
            reste = [x for x in js if not x.dort]
            if j.dort and reste:  # la patate ne reste pas chez un endormi
                donne(random.choice(reste))
                self.bump()
        self.attente("Ouf. Pas toi.")
        self.montre("patate")
        with cond:
            donne(etat["qui"])
            self.live = live
            self.bump()
        try:
            self.boucle(random.uniform(14, 30), saute, cache=True)
        finally:
            self.live = None
        with cond:
            perdu = etat["qui"]
        self.attente("BOUM")
        for j in js:
            self.points(j, -100 if j is perdu else 50)
        self.montre("message", txt="BOUM. " + perdu.nom + " a tout pris.", sous="−100", boum=True,
                    qui=perdu.id(), triste=True)
        self.dors(5)
        return perdu

    def m_traitre(self):
        self.titre("Le Traître", "", "casino", "traitre", True)
        js = self.actifs()
        self.montre("consigne", titre="Partager ou voler ?", sous="Zéro voleur : +100 chacun. Un seul : +400 pour lui. Plusieurs : −150 chacun.")
        r = self.collecte({j: self.v_choix("Partager ou voler ?", [{"txt": "Partager", "ic": "ange"}, {"txt": "Voler", "ic": "traitre"}]) for j in js}, 25)
        js = [j for j in js if j in r or not j.dort] or js
        vol = [j for j in js if r.get(j) == 1]
        bons = [j for j in js if j not in vol]
        for j in vol:
            j.stat("vol")
            self.points(j, 400 if len(vol) == 1 else -150)
        for j in bons:
            self.points(j, 100 if not vol else 0 if len(vol) == 1 else 50)
        if not vol:
            t, s = "Que des gentils", "+100 chacun"
        elif len(vol) == 1:
            t, s = vol[0].nom + " vous a tous volés", "+400"
        else:
            t, s = "Trop de raclures", ", ".join(j.nom for j in vol) + " : −150. Les autres : +50."
        self.montre("message", txt=t, sous=s, qui=vol[0].id() if len(vol) == 1 else None)
        self.dors(7)
        return random.choice(vol or js)

    def m_prefere(self):
        self.titre("Tu préfères", "La minorité perd.", "comics", "prefere", True)
        js = self.actifs()
        tiers = random.choice(js).nom
        o = [x.replace("{A}", tiers) for x in self.p["prefere"].tire()]
        self.montre("duel", titre="Tu préfères…", options=o)
        r = self.collecte({j: self.v_choix("Tu préfères…", o) for j in js}, 25)
        g = [[j for j, a in r.items() if a == k] for k in (0, 1)]
        if len(g[0]) != len(g[1]):
            for j in max(g, key=len):
                self.points(j, 100)
        self.montre("duel", titre="Tu préfères…", options=o,
                    lignes=[{"txt": o[k], "de": "", "votes": [j.nom for j in g[k]]} for k in (0, 1)])
        self.dors(8)
        mino = min([x for x in g if x] or [js], key=len)
        return random.choice(mino)

    def m_bosnie(self):
        self.titre("Bosnie ou pas Bosnie", "", "voyage", "bosnie", True)
        js = self.actifs()
        bon, temps = {j: 0 for j in js}, {j: 0 for j in js}
        for n in range(6):
            ville, oui, ou = self.tire("ville")
            self.montre("ville", nom=ville, num="%d/6" % (n + 1))
            t0 = time.time()
            r = self.collecte({j: self.v_choix(ville, ["Bosnie", "Pas Bosnie"]) for j in js}, 7)
            justes = [j for j, a in r.items() if (a == 0) == oui]
            for j in justes:
                bon[j] += 1
                temps[j] += min(7, j.quand - t0)
            self.montre("ville", nom=ville, ok=oui, ou=ou, num="%d/6" % (n + 1))
            self.dors(3)
        return self.classement("Géographes des Balkans", {j: bon[j] - temps[j] / 1000 for j in js},
                               lambda v: "%d/6" % round(v + .02), False, js)

    def m_sniper(self):
        self.titre("Le Sniper", "Le plus visé perd. Le gilet coûte 50, mais il renvoie les balles.", "polar", "sniper", True)
        js = self.actifs()
        self.montre("consigne", titre="Choisis ta cible", sous="", ic="sniper")
        r = self.collecte({j: self.v_choix("Tire sur…", [dict(x.id(), non=True) if x is j else x.id() for x in js] + [{"txt": "Gilet pare-balles, −50", "ic": "gilet"}])
                           for j in js}, 25)
        gilets = [j for j, a in r.items() if a == len(js)]
        tirs = {j: js[a] for j, a in r.items() if a < len(js)}
        for j in gilets:
            self.points(j, -50)
        c = {j: sum(1 for x in tirs.values() if x is j) for j in js}
        self.montre("barres", titre="Impacts", lignes=sorted([dict(j.id(), n=c[j]) for j in js], key=lambda x: -x["n"]))
        self.dors(5)
        m = max(c.values())
        if not m:
            self.montre("message", txt="Zéro coup de feu", sous="Bande de lâches")
            self.dors(4)
            return random.choice(js)
        vise = random.choice([j for j in js if c[j] == m])
        tireurs = [j for j, x in tirs.items() if x is vise]
        if vise in gilets:
            mort = random.choice(tireurs)
            self.points(vise, 250)
            txt, sous = "Ricochet ! " + mort.nom + " est à terre", vise.nom + " portait un gilet : +250"
        else:
            mort = vise
            for j in tireurs:
                self.points(j, 100)
            txt, sous = mort.nom + " est à terre", "+100 : " + ", ".join(j.nom for j in tireurs)
        self.points(mort, -150)
        self.montre("message", txt=txt, sous=sous, qui=mort.id(), triste=True, boum=True)
        self.dors(6)
        return mort

    def m_course(self):
        self.titre("Course de Blees", "Gauche, droite, gauche, droite.", "arcade", "course", True)
        js, but = self.actifs(), 50
        n = {j: 0 for j in js}
        self.montre("course", but=but, joueurs=[j.id() for j in js])

        def live(j, a):
            if j in n:
                n[j] = max(n[j], min(but, int(a)))
                self.data = {str(x.i): v for x, v in n.items()}
        self.live = live
        try:
            r = self.collecte({j: self.v_nombre("pas", 60, but=but) for j in js}, 28)
        finally:
            self.live = None
        res = {j: r[j] if j in r else 100 - n[j] for j in js if j in r or n[j]}
        return self.classement("Arrivée", res, lambda v: "%.1f s" % v if v < 49 else "%d/%d" % (100 - v, but), True, js)

    def m_bouton(self):
        self.titre("Le Bouton interdit", "Encaisse avant que ça pète. Chaque départ accélère la mèche.", "arcade", "bouton", True)
        js = self.actifs()
        etat = {"t": 0.0, "mur": time.time(), "vite": 1.0}
        boum = random.uniform(9, 22)
        gains = {}

        def pot():
            return int(20 * 1.17 ** etat["t"] / 10) * 10

        def diffuse():
            self.data = {"pot": pot(), "dedans": [j.i for j in js if j not in gains], "gains": {str(j.i): g for j, g in gains.items()}}

        def live(j, a):
            if j in js and j not in gains:
                gains[j] = pot()
                etat["vite"] *= 1.3
                self.vue(j, {"type": "attente", "txt": "+%d" % gains[j]})
                j.fini = True
                diffuse()

        def test():
            now = time.time()
            dt, etat["mur"] = now - etat["mur"], now
            if not self.pause:
                etat["t"] += dt * etat["vite"] * self.vitesse
            avant = self.data.get("pot")
            diffuse()
            if self.data["pot"] != avant:
                self.bump()
            return etat["t"] >= boum or tous()
        tous = self.patiente(js)
        self.montre("bouton", joueurs=[j.id() for j in js])
        with cond:
            for j in js:
                self.vue(j, {"type": "bouton"})
            self.live = live
            self.bump()
        try:
            self.boucle(90, test, cache=True)
        finally:
            self.live = None
        with cond:
            perdus = [j for j in js if j not in gains and not j.dort]
            perte = min(300, pot())
        self.attente("Fini")
        for j, g in gains.items():
            self.points(j, g)
        for j in perdus:
            self.points(j, -perte)
        if perdus:
            p = random.choice(perdus)
            self.montre("message", txt="BOUM", sous=", ".join(j.nom for j in perdus) + " : −%d" % perte, qui=p.id(), triste=True, boum=True)
        elif not gains:
            p = random.choice(js)
            self.montre("message", txt="Tout le monde dort", sous="", qui=p.id(), dort=True)
        else:
            p = min(gains, key=gains.get)
            self.montre("message", txt="Tout le monde a encaissé", sous="Le plus trouillard : " + p.nom, qui=p.id())
        self.dors(6)
        return p

    # ---------- fil principal ----------
    def salon(self):
        with cond:
            self.en_jeu, self.stop, self.pause, self.depart, self.live = False, False, False, None, None
            self.style, self.jeu, self.sortis = "monstre", None, {}
            if self.suite:  # mode test : on enchaîne sur un autre jeu
                self.depart, self.suite = self.suite, None
            elif self.test:
                for pid in [p for p, j in self.joueurs.items() if j.bot or j is self.toi]:
                    del self.joueurs[pid]
                self.test, self.toi, self.vitesse = False, None, VITESSE
            self.montre("salon")
            for j in self.joueurs.values():
                self.vue(j, {"type": "salon", "cats": CATS_TEL})
                j.fini = True
            self.bump()
            while self.depart is None:
                cond.wait(1)
            self.en_jeu, self.stop = True, False
            return self.depart

    def tourne(self):
        while True:
            opts = self.salon()
            try:
                self.lance(opts)
            except Stop:
                pass
            except Exception:
                traceback.print_exc()
                with cond:
                    self.stop = False
                try:
                    self.montre("message", txt="Petit plantage", sous="Le jeu revient au salon.")
                    self.dors(4)
                except Stop:
                    pass

    # ---------- requêtes ----------
    def etat(self, qui):
        d = {"v": self.version, "pause": self.pause, "en_jeu": self.en_jeu}
        if self.fin and not self.cache:
            d["reste"], d["duree"] = max(0, self.fin - time.time()), self.duree
        if qui == "ecran":
            d.update(ecran=self.ecran, jeu=self.jeu, data=self.data, url=self.url,
                     joueurs=[j.pub() for j in self.joueurs.values()],
                     jeux={k: v[0] for k, v in GRANDS.items()}, minis={k: v[0] for k, v in MINIS.items()},
                     dispo=[k for k in list(GRANDS) + list(MINIS) if self.dispo(k)], alcool=self.cartes.theme("alcool"),
                     annee=cartes.ANNEE, test=self.test, profil=self.cartes.r["profil"] or cartes.DEFAUT)
        else:
            j = self.joueurs[qui]
            d.update(vue=j.vue, fini=j.fini, moi=j.pub())
        return d

    def rejoint(self, nom):
        nom = nettoie(nom, 12)
        if not nom:
            raise ValueError("Il faut un prénom.")
        for j in self.joueurs.values():
            if norm(j.nom) == norm(nom) or j.nom.lower() == nom.lower():
                if not j.dort:
                    raise ValueError("Ce prénom est déjà pris.")
                j.revient()
                self.bump()
                return j.pid
        for j in self.sortis.values():
            if norm(j.nom) == norm(nom) or j.nom.lower() == nom.lower():
                del self.sortis[j.pid]
                j.vire = False
                j.revient()
                self.joueurs[j.pid] = j
                self.vue(j, {"type": "attente", "txt": "Tu entres à la prochaine manche"})
                j.fini = True
                self.bump()
                return j.pid
        j = self.nouveau(nom)
        if not j:
            raise ValueError("C'est complet.")
        self.vue(j, {"type": "attente", "txt": "Tu entres à la prochaine manche"} if self.en_jeu else {"type": "salon", "cats": CATS_TEL})
        j.fini = True
        self.bump()
        return j.pid

    def nouveau(self, nom):
        def places():
            return [i for i in range(MAX_JOUEURS) if i not in {j.i for d in (self.joueurs, self.sortis) for j in d.values()}]
        libres = places()
        if not libres and self.sortis:
            del self.sortis[next(iter(self.sortis))]
            libres = places()
        if not libres:
            return None
        j = Joueur(secrets.token_hex(8), libres[0], nom)
        self.joueurs[j.pid] = j
        self.vue(j, {"type": "attente", "txt": "C'est parti"})
        j.fini = True
        return j

    def repond(self, j, vid, a):
        if j.fini or vid != j.vue.get("id") or not j.check:
            return
        j.rep, j.fini, j.quand = j.check(a), True, time.time()
        self.bump()

    def commande(self, c):
        k = c.get("cmd")
        if k == "depart" and not self.en_jeu:
            if len([j for j in self.joueurs.values() if j.la]) < 3:
                raise ValueError("Il faut au moins 3 joueurs.")
            self.cartes.relit()  # au cas où un fichier a changé
            self.charge_cartes()
            if not self.cartes.theme("alcool"):
                c["alcool"] = False
            self.depart = c
        elif k == "test":
            if self.en_jeu and not self.test:
                raise ValueError("Une vraie partie est en cours.")
            if c.get("jeu") not in ["tout", "predictions"] + list(GRANDS) + list(MINIS):
                raise ValueError("Jeu inconnu.")
            if c["jeu"] not in ("tout", "predictions") and not self.dispo(c["jeu"]):
                raise ValueError("Ce jeu n'a plus aucune carte allumée.")
            c.update(gages=True, alcool=self.cartes.theme("alcool"))
            self.ajoute_robots()
            if len(self.actifs()) < 3:
                raise ValueError("Plus de place pour les Bleebots.")
            self.test = True
            if self.en_jeu:
                self.suite, self.stop = c, True
            else:
                self.depart = c
            self.bump()
            return {"pid": self.toi.pid if self.toi else ""}
        elif k == "auto":
            self.auto = bool(c["oui"])
        elif k == "vitesse" and self.test:
            self.vitesse = VITESSE * max(1, min(5, int(c["x"])))
        elif k == "passe":
            self.passe = True
        elif k == "pause" and self.en_jeu:
            self.pause = not self.pause
        elif k == "stop" and self.en_jeu:
            self.stop = True
        elif k == "vire":
            for pid, j in list(self.joueurs.items()):
                if j.i == c.get("i") and (j.dort or not self.en_jeu):  # en jeu, seulement un endormi
                    del self.joueurs[pid]
                    j.vire = True
                    if self.en_jeu:
                        self.sortis[pid] = j
        self.bump()


def gribouille():
    """Dessin d'un faux joueur : une patate avec un visage."""
    cx, cy, R = random.randint(150, 250), random.randint(150, 250), random.randint(70, 130)
    rond = lambda x, y, r, n=18: [int(v) for a in range(n + 1) for v in (
        x + r * random.uniform(.88, 1.1) * math.cos(a * 6.283 / n), y + r * random.uniform(.88, 1.1) * math.sin(a * 6.283 / n))]
    t = [(rond(cx, cy, R), random.randint(0, 4))] + [(rond(cx + d * R // 3, cy - R // 4, 10, 8), 0) for d in (-1, 1)]
    t.append(([cx - R // 2, cy + R // 3, cx, cy + R // 2 + random.randint(-20, 30), cx + R // 2, cy + R // 3], 1))
    t += [([cx + d * R, cy, cx + d * (R + 60), cy + random.randint(-70, 70)], 0) for d in (-1, 1)]
    return [{"c": c, "w": 5, "p": p} for p, c in t]


GRANDS = {
    "bluff": ("Le Bluff", Partie.j_bluff),
    "qui": ("Qui de nous…", Partie.j_qui),
    "dessin": ("Dessin pourri", Partie.j_dessin),
    "jamais": ("Je n'ai jamais", Partie.j_jamais),
    "punch": ("Punchlines", Partie.j_punch),
    "imposteur": ("L'Imposteur", Partie.j_imposteur),
    "encheres": ("Enchères de la honte", Partie.j_encheres),
    "redflag": ("Red Flag", Partie.j_redflag),
    "tribunal": ("Le Tribunal", Partie.j_tribunal),
    "confession": ("Qui a écrit ça ?", Partie.j_confession),
    "telephone": ("Téléphone dessiné", Partie.j_telephone),
}
MINIS = {
    "bouchon": ("Fais sauter le bouchon", Partie.m_bouchon),
    "reflexe": ("Réflexe", Partie.m_reflexe),
    "patate": ("Patate chaude", Partie.m_patate),
    "chrono": ("Chrono aveugle", Partie.m_chrono),
    "traitre": ("Le Traître", Partie.m_traitre),
    "prefere": ("Tu préfères", Partie.m_prefere),
    "bosnie": ("Bosnie ou pas Bosnie", Partie.m_bosnie),
    "sniper": ("Le Sniper", Partie.m_sniper),
    "course": ("Course de Blees", Partie.m_course),
    "bouton": ("Le Bouton interdit", Partie.m_bouton),
}
G = Partie()


class Requete(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    timeout = 60

    def log_message(self, *a):
        pass

    def envoie(self, corps, type_="application/json", code=200):
        if not isinstance(corps, bytes):
            corps = json.dumps(corps, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", type_ + "; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corps)

    def do_GET(self):
        try:
            u = urlparse(self.path)
            if u.path == "/api/etat":
                return self.etat(parse_qs(u.query))
            if u.path == "/api/cartes":
                self.local()
                with cond:
                    return self.envoie(G.cartes.etat())
            if u.path == "/api/export":
                return self.export(parse_qs(u.query).get("pack", [""])[0])
            page = {"/perso": "perso.html", "/": "telephone.html", "/ecran": "ecran.html", "/test": "test.html",
                    "/commun.js": "commun.js", "/son.js": "son.js", "/logo.svg": "logo.svg"}.get(u.path)
            if not page:
                return self.envoie(b"", "text/plain", 404)
            if page.endswith(".html"):
                with open(os.path.join(ICI, page), encoding="utf-8") as f:
                    return self.envoie(f.read().replace("@SOUS@", G.cartes.r["sous"]).encode(), "text/html")
            with open(os.path.join(ICI, page), "rb") as f:
                self.envoie(f.read(), "image/svg+xml" if page.endswith(".svg") else "text/javascript")
        except ValueError as e:
            self.envoie({"erreur": str(e)}, code=403)
        except OSError:
            self.close_connection = True

    def local(self):
        """Les cartes et le mode test sont réservés au PC du jeu, pour ne rien spoiler."""
        if self.client_address[0] != self.connection.getsockname()[0]:
            raise ValueError("Ouvre cette page sur le PC du jeu.")

    def export(self, nom):
        self.local()
        with cond:
            if nom not in G.cartes.profils:
                raise ValueError("Pack introuvable.")
            corps = cartes.en_texte(nom, G.cartes.profils[nom]).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.send_header("Content-Disposition", "attachment; filename*=UTF-8\'\'" + quote(nom + ".txt"))
        self.end_headers()
        self.wfile.write(corps)

    def etat(self, q):
        qui, v = q.get("qui", [""])[0], q.get("v", ["0"])[0]
        fin = time.time() + (10 if qui == "ecran" else 5)
        with cond:
            if qui in G.joueurs:
                G.joueurs[qui].revient()
            while True:
                if qui != "ecran" and qui not in G.joueurs:
                    d = {"inconnu": True}
                    break
                if str(G.version) != v or time.time() >= fin:
                    d = G.etat(qui)
                    break
                cond.wait(max(0.01, fin - time.time()))
        self.envoie(d)

    def do_POST(self):
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n > 600000:
                self.close_connection = True
                return self.envoie({"erreur": "Trop gros."}, code=413)
            brut = self.rfile.read(n)
            try:
                d = json.loads(brut)
                with cond:
                    out = self.action(urlparse(self.path).path, d) or {"ok": True}
            except ValueError as e:
                out = {"erreur": str(e)}
            except (KeyError, TypeError, AttributeError, OverflowError):
                out = {"erreur": "Requête invalide."}
            self.envoie(out)
        except OSError:
            self.close_connection = True

    def action(self, chemin, d):
        if chemin == "/api/rejoint":
            return {"pid": G.rejoint(d["nom"])}
        if chemin == "/api/hote":
            if d.get("cmd") in ("test", "auto", "vitesse"):
                self.local()
            return G.commande(d)
        if chemin == "/api/cartes":
            self.local()
            try:
                out = G.cartes.action(d)
            except OSError:
                raise ValueError("Impossible d'écrire dans le dossier cartes.")
            G.charge_cartes()
            return dict(G.cartes.etat(), **out)
        j = G.joueurs[d["pid"]]
        if chemin == "/api/part":  # la page se ferme ou passe en arrière-plan
            j.parti = True
            return
        j.revient()
        if chemin == "/api/repond":
            G.repond(j, d["vid"], d["a"])
        elif chemin == "/api/live" and G.live and d["vid"] == j.vue.get("id") and not G.pause:
            G.live(j, d["a"])
            G.bump()
        elif chemin == "/api/perso":
            if d["genre"] not in cartes.CATS:
                raise ValueError("Type inconnu.")
            G.cartes.ajoute(d["genre"], nettoie(d["txt"], 400))
            G.charge_cartes()


def ip_locale():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 9))  # aucun paquet n'est envoyé
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--ip")
    args = ap.parse_args()
    G.url = "http://%s:%d" % (args.ip or ip_locale(), args.port)
    ThreadingHTTPServer.daemon_threads = True
    ThreadingHTTPServer.handle_error = lambda *a: None  # téléphones qui coupent la connexion
    ThreadingHTTPServer.request_queue_size = 64
    # sous Windows, cette option laisserait deux jeux s'ouvrir sur le même port
    ThreadingHTTPServer.allow_reuse_address = os.name != "nt"
    try:
        srv = ThreadingHTTPServer(("0.0.0.0", args.port), Requete)
    except OSError:
        raise SystemExit("Le port %d est déjà pris : Bleebox tourne peut-être déjà. Sinon, ajoute --port %d." % (args.port, args.port + 1))
    threading.Thread(target=G.tourne, daemon=True).start()
    threading.Thread(target=G.robots, daemon=True).start()
    print("Écran de jeu :  http://localhost:%d/ecran" % args.port)
    print("Téléphones   :  " + G.url)
    if os.name == "nt":
        print("Si Windows demande une autorisation réseau, accepte, sinon les téléphones ne passent pas.")
    print("Ctrl+C pour quitter.", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
