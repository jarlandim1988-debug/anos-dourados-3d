#!/bin/bash
# Esculpe todas as peças, monta os bonecos e gera o jogo de novo (cerca de 1 minuto).
# Precisa de Python 3.13 com: pip install bpy==5.3.1 numpy scipy scikit-image
# Para usar outro Python: PYTHON=/caminho/python bash blender/refazer.sh
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
CACHE=$(mktemp -d)
trap 'rm -rf "$CACHE"' EXIT
for grupo in rosto cabelos cabelos2 roupas acessorios; do "$PY" pecas.py "$grupo" "$CACHE" & done
wait
"$PY" montar.py "$CACHE" .
mv modelos.js ../src/
bash ../src/build.sh
