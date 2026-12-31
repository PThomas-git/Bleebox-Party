#!/bin/sh
# Lance Bleebox : bash lancer.sh   (options : --port 8001  --ip 192.168.1.20)
cd "$(dirname "$0")" || exit 1
command -v python3 >/dev/null || { echo "Il faut Python : sudo apt install python3"; exit 1; }
exec python3 lancer.py "$@"
