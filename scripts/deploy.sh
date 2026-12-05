#!/usr/bin/env bash
# Build the site and publish site/dist to the gh-pages branch (GitHub Pages preview).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/site" && npx astro build
cd "$ROOT/site/dist"
touch .nojekyll            # Jekyll would otherwise hide Astro's _astro/ folder
rm -rf .git && git init -q -b gh-pages && git add -A
git commit -qm "Deploy preview $(date -u +%Y-%m-%dT%H:%MZ)"
git -c credential.helper= -c "credential.helper=!gh auth git-credential" \
  push -f "https://github.com/yaya-amax/ng-couture.git" gh-pages
rm -rf .git
