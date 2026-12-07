#!/usr/bin/env bash
# Gera em dist/ o zip da versão atual do plugin:
#   orbe-marketing-vX.Y.Z.zip   plugin completo, para subir no Claude (Cowork, Desktop) ou guardar
# Roda a validação antes. Se a validação falhar, não empacota.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validar.py
V=$(python3 -c "import json;print(json.load(open('.claude-plugin/plugin.json'))['version'])")
rm -rf dist && mkdir -p dist/stage/orbe-marketing
tar --exclude=./.git --exclude=./dist --exclude=./.gitignore --exclude='__pycache__' --exclude='.DS_Store' -cf - . | tar -xf - -C dist/stage/orbe-marketing
(cd dist/stage && zip -rq "../orbe-marketing-v$V.zip" orbe-marketing -x '*.DS_Store')
rm -rf dist/stage
ls -lh dist | tail -n +2
