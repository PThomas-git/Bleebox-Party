#!/bin/bash
# Lance Bleebox : bash lancer.sh   (options : --port 8001  --ip 192.168.1.20)
# Se met à jour depuis GitHub au démarrage. Sans internet, lance la version déjà là.
principal() {
  cd "$(dirname "$0")" || exit 1
  if [ -d .git ] && [ -z "$BLEEBOX_A_JOUR" ] && command -v git >/dev/null; then
    avant=$(git rev-parse HEAD)
    if GIT_TERMINAL_PROMPT=0 timeout 20 git pull --ff-only -q; then
      if [ "$avant" != "$(git rev-parse HEAD)" ]; then
        if python3 -c 'import cartes, contenu, server' 2>/dev/null; then
          echo "Bleebox mis à jour."
        else
          echo "Mise à jour cassée, on garde l'ancienne version."
          git reset -q --keep "$avant"
        fi
        BLEEBOX_A_JOUR=1 exec bash lancer.sh "$@"
      fi
    else
      echo "Pas de mise à jour cette fois, on lance la version déjà là."
    fi
  fi
  port=8000; precedent=
  for a in "$@"; do [ "$precedent" = --port ] && port=$a; precedent=$a; done
  (sleep 1; xdg-open "http://localhost:$port/ecran" >/dev/null 2>&1) &
  exec python3 server.py "$@"
}
principal "$@"; exit
