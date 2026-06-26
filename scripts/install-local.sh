#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

python3 scripts/generate-icon.py
npx --yes @vscode/vsce@latest package

VERSION="$(node -p "require('./package.json').version")"
VSIX="$ROOT/weboff-schwarzwald-${VERSION}.vsix"

if command -v cursor >/dev/null 2>&1; then
  cursor --install-extension "$VSIX"
fi

if command -v code >/dev/null 2>&1 && [[ "$(command -v code)" != "$(command -v cursor)" ]]; then
  code --install-extension "$VSIX"
fi

echo "Done. Reload window and select: Weboff Schwarzwald"
