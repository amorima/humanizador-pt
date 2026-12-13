#!/usr/bin/env bash
# Cria dist/humanizador-pt.zip e dist/humanizador-pt.skill a partir de skills/humanizador-pt.
# O ZIP tem a pasta humanizador-pt/ no topo, com o SKILL.md lá dentro, que é o formato
# aceite pelo Claude (web e desktop) ao carregar uma skill.
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
NOME="humanizador-pt"
DIST="$RAIZ/dist"

python3 "$RAIZ/ferramentas/validar.py"

rm -rf "$DIST"
mkdir -p "$DIST"
cd "$RAIZ/skills"
find "$NOME" -name '__pycache__' -prune -o -type f -print | sort | zip -q -X "$DIST/$NOME.zip" -@
cp "$DIST/$NOME.zip" "$DIST/$NOME.skill"

echo "Criado: $DIST/$NOME.zip"
echo "Criado: $DIST/$NOME.skill"
