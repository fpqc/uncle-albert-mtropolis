#!/usr/bin/env bash
# Run in an MSYS2 UCRT64 shell with Git for Windows on PATH.
set -euo pipefail

[[ ${MSYSTEM:-} == UCRT64 ]] || { echo "Use MSYS2 UCRT64" >&2; exit 2; }
repo=$(cd "$(dirname "$0")/.." && pwd)
archive=$(realpath "${1:?pinned ScummVM source.tar}")
staging=$(realpath -m "${2:?new output directory}")
expected=2bbefad4a420d18cb50a67e18749df05638f1c9e
[[ $staging == "$repo/.private/"* ]] || { echo "Stage the build inside the workspace's .private directory" >&2; exit 2; }
[[ $(git get-tar-commit-id <"$archive") == "$expected" ]]
[[ ! -e $staging ]] || { echo "Output directory already exists" >&2; exit 2; }
build_root=$(realpath -m "$repo/.private/album-win64-build")
[[ $build_root == "$repo/.private/"* ]] || { echo "Build directory resolves outside the workspace" >&2; exit 2; }
mkdir -p "$build_root/tmp"
export TMPDIR="$build_root/tmp"
export TMP="$(cygpath -w "$TMPDIR")"
export TEMP="$TMP"
build=$(mktemp -d "$build_root/album-win64.XXXXXXXX")
printf 'Build directory %s\n' "$build"
cd "$build"
tar xf "$archive"

# Apply the patches to the extracted source instead of discovering the parent repository.
export GIT_CEILING_DIRECTORIES="$(cygpath -w "$build_root")"
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "Extracted build must be outside Git worktree discovery" >&2
    exit 2
fi
# Keep the experimental detector switches independent of the engine changes.
export LC_ALL=C
case ${3:-all} in
    albert-test) games=(album voyage island) ;;
    all) games=(album voyage island worldbroke fairytale kodp maisy) ;;
    album|voyage|island|worldbroke|fairytale|kodp|maisy) games=("$3") ;;
    *) echo "Choose all, album, voyage, island, worldbroke, fairytale, kodp, maisy or albert-test" >&2; exit 2 ;;
esac
patches=()
for game in "${games[@]}"; do
    patches+=("$repo/patches/dev/$game-win-en-detector.patch")
done
while IFS= read -r entry; do
    [[ $entry =~ ^engine/[0-9][0-9]-[a-z-]+\.patch$ ]] || { echo "Invalid patch: $entry" >&2; exit 2; }
    patches+=("$repo/patches/$entry")
done < "$repo/patches/series"
(( ${#patches[@]} > ${#games[@]} )) || { echo "Empty engine series" >&2; exit 2; }
if [[ ${3:-all} == albert-test ]]; then
    patches+=("$repo/patches/dev/albert-regression.patch")
fi
for patch in "${patches[@]}"; do
    git apply --verbose --whitespace=error "$patch"
done
bash configure --disable-all-engines --enable-engine=mtropolis --disable-detection-full \
    --enable-release --disable-debug --disable-cloud --disable-libcurl --disable-discord \
    --disable-sndio --disable-alsa --disable-vorbis --disable-flac --disable-windows-console \
    --disable-nasm --with-sdl-prefix=/ucrt64
make -j"${JOBS:-7}"

mkdir -p "$staging/licenses-runtime"
cp "$repo"/fonts/{ua-mono-*.bdf,OFL.txt} "$staging/"
strip -o "$staging/scummvm.exe" scummvm.exe
cp /ucrt64/bin/{SDL2,SDL3,libiconv-2,libpng16-16,libz-1,zlib1,libwinpthread-1}.dll "$staging/"
cp -r AUTHORS COPYRIGHT COPYING LICENSES "$staging/"
cp -r /ucrt64/share/licenses/{sdl2-compat,SDL3,libiconv,libpng,zlib,libgcc,libstdc++,libwinpthread} "$staging/licenses-runtime/"
{
    printf 'ScummVM %s\n' "$expected"
    printf 'Experimental detectors %s\n' "${games[*]}"
    for patch in "${patches[@]}"; do
        (cd "$(dirname "$patch")" && sha256sum "$(basename "$patch")")
    done
} >"$staging/BUILD.txt"
(
    cd "$staging"
    # The preview activator requires SHA256SUMS. Never activate a probe build.
    if [[ ${3:-all} == albert-test ]]; then
        echo "Diagnostic player only. Use tools/albert-regression.py." >> BUILD.txt
        exit 0
    fi
    sha256sum scummvm.exe ./*.dll ua-mono-*.bdf OFL.txt >SHA256SUMS
)
