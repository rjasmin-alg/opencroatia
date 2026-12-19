#!/usr/bin/env bash
# Deploy the atlas page to https://materijali.online/opencroatia/ (served by the vhost root, no nginx snippet).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -I tools/validate.py >/dev/null
cp catalog/resources.json site/resources.json
HOST=${DEPLOY_HOST:-root@materijali.online}
DEST=${DEPLOY_PATH:-/var/www/materijali-online/opencroatia}
rsync -az --delete --chmod=D755,F644 site/ "$HOST:$DEST/"
echo "deployed to https://materijali.online/opencroatia/"
