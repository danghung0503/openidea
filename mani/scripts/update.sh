#!/usr/bin/env bash
# Merges the latest stable OpenIDEA release into this branch and bumps versions.env.
# Conflicts stop the script: resolve them, commit, then run it again.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd); cd "$here/.."
source mani/versions.env
[[ -z $(git status --porcelain) ]] || { echo "commit or drop local changes first" >&2; exit 1; }
oi=$(gh release view -R l0ng-ai/openidea --json tagName -q .tagName)
ja=$(gh release view -R l0ng-ai/java-analyzer --json tagName -q .tagName)
echo "OpenIDEA $OPENIDEA_TAG -> $oi; java-analyzer $JAVA_ANALYZER_TAG -> $ja"
git fetch --no-tags https://github.com/l0ng-ai/openidea.git "refs/tags/$oi:refs/tags/$oi"
git merge --no-edit "$oi"
# do the java-analyzer patches still apply?
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 -b "$ja" https://github.com/l0ng-ai/java-analyzer.git "$tmp/ja"
for p in mani/patches/java-analyzer/*.patch; do
  git -C "$tmp/ja" apply "$here/patches/java-analyzer/$(basename "$p")" || { echo "$p needs a rebase onto $ja; versions.env unchanged" >&2; exit 1; }
done
if [[ $oi != "$OPENIDEA_TAG" || $ja != "$JAVA_ANALYZER_TAG" ]]; then
  sed -i '' -e "s/^OPENIDEA_TAG=.*/OPENIDEA_TAG=$oi/" -e "s/^JAVA_ANALYZER_TAG=.*/JAVA_ANALYZER_TAG=$ja/" -e "s/^MANI_BUILD=.*/MANI_BUILD=1/" mani/versions.env
  git commit -q -m "mani: OpenIDEA $oi, java-analyzer $ja" mani/versions.env
fi
echo "Next: run the tests, push, then mani/scripts/build-mac.sh --publish"
