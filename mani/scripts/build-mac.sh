#!/usr/bin/env bash
# Cross-builds the Windows x64 binaries on macOS into mani/dist/:
#   OpenIDEA_<ver>_x64-mani-setup.exe, java-analyzer-mani.exe, prefetch.exe
# Needs: brew install llvm lld makensis; cargo-xwin (its use accepts Microsoft's Build Tools licence);
#        rustup target add x86_64-pc-windows-msvc; pnpm 11; Node 22.
# Keep target/ and mani/.work/ between runs: only changed crates are compiled again.
# --fast: 16 codegen units and no LTO, for trying a change; bigger and slower exe, so it can't be published.
# --publish also uploads them to the GitHub release mani-<ver>-<build>; its tag starts the bundle workflow.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd); root=$(dirname "$here")
source "$here/versions.env"
repo=danghung0503/openidea
target=x86_64-pc-windows-msvc
dist=$here/dist; work=$here/.work
export PATH=/opt/homebrew/opt/llvm/bin:$PATH XWIN_ARCH=x86_64 AWS_LC_SYS_PREBUILT_NASM=1
# makensis dies with std::bad_alloc on macOS under the C locale
export LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8
fast=; publish=
for a in "$@"; do case $a in --fast) fast=1 ;; --publish) publish=1 ;; *) echo "unknown option: $a" >&2; exit 1 ;; esac; done
[[ -z $fast || -z $publish ]] || { echo "--fast builds are for testing, not for --publish" >&2; exit 1; }
[[ -z $fast ]] || export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_PROFILE_RELEASE_LTO=off
export CARGO_INCREMENTAL=0 CARGO_PROFILE_RELEASE_STRIP=debuginfo CARGO_PROFILE_RELEASE_DEBUG=0
for c in clang-cl lld-link makensis cargo-xwin pnpm; do command -v $c >/dev/null || { echo "missing: $c" >&2; exit 1; }; done
[[ $(pnpm -v) == 11.* ]] || { echo "pnpm 11 required (found $(pnpm -v))" >&2; exit 1; }
rm -rf "$dist"; mkdir -p "$dist" "$work"

# java-analyzer + patches
ja=$work/java-analyzer
[[ -d $ja/.git ]] || git clone -q --depth 1 -b "$JAVA_ANALYZER_TAG" https://github.com/l0ng-ai/java-analyzer.git "$ja"
git -C "$ja" fetch -q --depth 1 origin tag "$JAVA_ANALYZER_TAG"
git -C "$ja" checkout -q -f "$JAVA_ANALYZER_TAG"; git -C "$ja" clean -fdq -e target
for p in "$here"/patches/java-analyzer/*.patch; do git -C "$ja" apply --whitespace=nowarn "$p"; done
(cd "$ja" && cargo xwin build --release --locked --target $target -p java-analyzer)
cp "$ja/target/$target/release/java-analyzer.exe" "$dist/java-analyzer-mani.exe"

# OpenIDEA (the fixes are commits on this branch) + its tool installer
cd "$root"
pnpm install --frozen-lockfile
# tauri takes the first tauri.conf.json it finds; mobile/ would win over src-tauri/
mv mobile/tauri.conf.json "$work/"
mkdir -p crates/ide-tools/examples; cp "$here/prefetch/prefetch.rs" crates/ide-tools/examples/prefetch.rs
trap 'mv "$work/tauri.conf.json" "$root/mobile/"; rm -f "$root/crates/ide-tools/examples/prefetch.rs"; rmdir "$root/crates/ide-tools/examples" 2>/dev/null || true' EXIT
pnpm exec tauri build --runner cargo-xwin --target $target --bundles nsis --config '{"bundle":{"createUpdaterArtifacts":false}}'
for f in target/$target/release/bundle/nsis/*_"${OPENIDEA_TAG#v}"_x64-setup.exe; do cp "$f" "$dist/$(basename "$f" -setup.exe)-mani-setup.exe"; done
cargo xwin build --release --locked --target $target -p ide-tools --example prefetch
cp target/$target/release/examples/prefetch.exe "$dist/"
(cd "$dist" && shasum -a 256 *.exe > SHA256SUMS && ls -la)

if [[ -n $publish ]]; then
  # never a v* tag: that would start upstream's release workflow in the fork
  tag=mani-${OPENIDEA_TAG#v}-$MANI_BUILD
  gh release create "$tag" -R $repo --target mani --title "OpenIDEA ${OPENIDEA_TAG#v} (mani $MANI_BUILD)" \
    --notes "OpenIDEA $OPENIDEA_TAG and java-analyzer $JAVA_ANALYZER_TAG with the fixes in mani/. Unsigned Windows x64 builds." "$dist"/*
  echo "The new tag starts the bundle job: gh run watch -R $repo"
fi
