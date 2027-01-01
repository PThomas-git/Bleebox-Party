# -*- coding: utf-8 -*-
"""Met Bleebox à jour depuis GitHub, puis le lance. Même chose sous Windows et Linux.
Passe par lancer.bat (Windows) ou lancer.sh (Linux). Sans internet, lance la version déjà là."""
import os
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser

ICI = os.path.dirname(os.path.abspath(__file__))
ENV = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never", BLEEBOX_A_JOUR="1")


def git(*a, delai=10):
    r = subprocess.run(("git",) + a, cwd=ICI, env=ENV, timeout=delai, stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True)
    if r.returncode:
        raise OSError("git " + a[0])
    return r.stdout.strip()


def met_a_jour():
    """True si une nouvelle version qui marche vient d'arriver."""
    if os.environ.get("BLEEBOX_A_JOUR") or not os.path.isdir(os.path.join(ICI, ".git")) or not shutil.which("git"):
        return False
    try:
        avant = git("rev-parse", "HEAD")
        git("pull", "--ff-only", "-q", delai=20)
        if git("rev-parse", "HEAD") == avant:
            return False
        if subprocess.run([sys.executable, "-c", "import cartes, contenu, server"], cwd=ICI, stderr=subprocess.DEVNULL).returncode:
            print("Mise à jour cassée, on garde l'ancienne version.", flush=True)
            git("reset", "-q", "--keep", avant)
            return False
        print("Bleebox mis à jour.", flush=True)
        return True
    except (OSError, subprocess.SubprocessError):
        print("Pas de mise à jour cette fois, on lance la version déjà là.", flush=True)
        return False


def deja_ouvert(port):
    """True si un Bleebox tourne déjà sur ce port."""
    try:
        sans_proxy = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with sans_proxy.open("http://127.0.0.1:%d/ecran" % port, timeout=2) as r:
            return b"<title>Bleebox" in r.read(2000)
    except (OSError, ValueError):
        return False


def navigateur(port):
    url = "http://localhost:%d/ecran" % port
    if os.name != "nt" and shutil.which("xdg-open"):  # à part, pour que Ctrl+C ne ferme pas aussi le navigateur
        subprocess.Popen(["xdg-open", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    else:
        webbrowser.open(url)


def ouvre(port, jeu):
    """Ouvre l'écran dès que le jeu répond."""
    for _ in range(60):
        time.sleep(.25)
        if jeu.poll() is not None:
            return
        try:
            socket.create_connection(("127.0.0.1", port), 1).close()
            break
        except OSError:
            pass
    navigateur(port)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    args = sys.argv[1:]
    port = 8000
    for i, a in enumerate(args):
        if a == "--port" and args[i + 1:i + 2] and args[i + 1].isdigit():
            port = int(args[i + 1])
    if deja_ouvert(port):
        print("Bleebox tourne déjà, on rouvre son écran. Pour le fermer : le bouton « Quitter ».", flush=True)
        return navigateur(port)
    if met_a_jour():  # le lanceur a pu changer aussi
        os.environ.update(ENV)
        if os.name != "nt":
            os.execv(sys.executable, [sys.executable, os.path.join(ICI, "lancer.py")] + args)
        return subprocess.call([sys.executable, os.path.join(ICI, "lancer.py")] + args)
    jeu = subprocess.Popen([sys.executable, "server.py"] + args, cwd=ICI)
    for s in ("SIGTERM", "SIGHUP"):  # fermer le lanceur ferme aussi le jeu
        if hasattr(signal, s):
            signal.signal(getattr(signal, s), lambda *a: jeu.terminate())
    threading.Thread(target=ouvre, args=(port, jeu), daemon=True).start()
    while True:
        try:
            return jeu.wait()
        except KeyboardInterrupt:  # Ctrl+C arrive aussi au jeu, qui se ferme tout seul
            pass


if __name__ == "__main__":
    sys.exit(main())
