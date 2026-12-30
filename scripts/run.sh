#!/usr/bin/env bash
# Lance le dashboard. À exécuter avec l'environnement virtuel activé.
set -eu

# Se place à la racine du projet, quel que soit le dossier de départ.
cd "$(dirname "$0")/.."

python -m src.app.dashboard
