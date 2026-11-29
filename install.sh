#!/usr/bin/env bash
# Visonic Themes for Typora - macOS / Linux Installer
# https://github.com/YXX168/Visonic-Themes

set -e

echo "============================================"
echo "    Visonic Themes for Typora Installer"
echo "============================================"
echo

# Detect Operating System
OS_TYPE="$(uname -s)"
case "${OS_TYPE}" in
    Darwin*)
        THEME_DIR="${HOME}/Library/Application Support/abnerworks.Typora/themes"
        ;;
    Linux*)
        THEME_DIR="${XDG_CONFIG_HOME:-${HOME}/.config}/Typora/themes"
        ;;
    *)
        echo "[ERROR] Unsupported operating system: ${OS_TYPE}"
        echo "Please install themes manually following README.md."
        exit 1
        ;;
esac
THEME_DIR="${1:-${THEME_DIR}}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="${SCRIPT_DIR}/themes"
[ ! -d "${SOURCE_DIR}" ] && SOURCE_DIR="${SCRIPT_DIR}"

# Validate the distribution before changing the user's theme directory.
shopt -s nullglob
THEME_FILES=("${SOURCE_DIR}"/*.css)
if [ "${#THEME_FILES[@]}" -eq 0 ]; then
    echo "[ERROR] No theme CSS files found: ${SOURCE_DIR}" >&2
    exit 1
fi
if [ ! -d "${SCRIPT_DIR}/visonic-fonts" ]; then
    echo "[ERROR] Missing visonic-fonts. Use the full Release package or repository." >&2
    exit 1
fi
if [ ! -d "${SCRIPT_DIR}/custom-fonts" ]; then
    echo "[ERROR] Missing custom-fonts. Use the full Release package or repository." >&2
    exit 1
fi

# Ensure Typora theme directory exists
if [ ! -d "${THEME_DIR}" ]; then
    echo "[INFO] Creating Typora theme directory: ${THEME_DIR}"
    mkdir -p "${THEME_DIR}"
fi

echo "[1/4] Cleaning up legacy pre-v1.6.0 theme/font filenames (preserving unrelated user themes)..."
LEGACY_THEMES=(
    "cyberpunk-neon.css"
    "kyoto-paper.css"
    "obsidian-gold.css"
    "pure-cobalt.css"
    "spatial-aurora.css"
    "synthwave-retro.css"
    "visonic-egoism-fancy.css"
    "visonic-egoism-geek.css"
    "visonic-egoism-hope.css"
    "visonic-egoism-joint.css"
    "visonic-egoism-solaris.css"
    "visonic-egoism-thinking.css"
    "visonic-glass-glacier.css"
    "visonic-glass-obsidian.css"
    "visonic-streamer-ember.css"
    "visonic-streamer-frost.css"
    "visonic-streamer-indigo.css"
    "visonic-streamer-matrix.css"
    "visonic-streamer-nebula.css"
    "visonic-streamer-sakura.css"
    "visonic-streamer-sunset.css"
)
LEGACY_FONTS=(
    "CinzelDecorative-Bold.ttf"
    "ShareTechMono.ttf"
)
CLEANED=0
for old_css in "${LEGACY_THEMES[@]}"; do
    if [ -f "${THEME_DIR}/${old_css}" ]; then
        rm -f "${THEME_DIR}/${old_css}"
        CLEANED=$((CLEANED + 1))
    fi
done
for old_font in "${LEGACY_FONTS[@]}"; do
    if [ -f "${THEME_DIR}/custom-fonts/${old_font}" ]; then
        rm -f "${THEME_DIR}/custom-fonts/${old_font}"
        CLEANED=$((CLEANED + 1))
    fi
done
echo "      [OK] Cleaned ${CLEANED} legacy files"

echo
echo "[2/4] Installing font assets (visonic-fonts & custom-fonts)..."
mkdir -p "${THEME_DIR}/visonic-fonts"
cp -R "${SCRIPT_DIR}/visonic-fonts/"* "${THEME_DIR}/visonic-fonts/"
echo "      [OK] Installed visonic-fonts"
mkdir -p "${THEME_DIR}/custom-fonts"
cp -R "${SCRIPT_DIR}/custom-fonts/"* "${THEME_DIR}/custom-fonts/"
echo "      [OK] Installed custom-fonts"

echo
echo "[3/4] Installing theme files..."
COUNT=0
for f in "${THEME_FILES[@]}"; do
    if [ -f "$f" ]; then
        cp -f "$f" "${THEME_DIR}/"
        COUNT=$((COUNT + 1))
    fi
done
echo "      [OK] Installed ${COUNT} theme files to ${THEME_DIR}"

echo
echo "[4/4] Setting default theme bridge (github.user.css)..."
DEFAULT_THEME="streamer-nebula"
DEFAULT_BRIDGE="${THEME_DIR}/github.user.css"
if [ -f "${THEME_DIR}/${DEFAULT_THEME}.css" ]; then
    if [ -f "${DEFAULT_BRIDGE}" ]; then
        cp -f "${DEFAULT_BRIDGE}" "${DEFAULT_BRIDGE}.bak"
    fi
    cat <<EOF > "${DEFAULT_BRIDGE}"
/* Visonic Themes auto default bridge. Delete this file to restore Typora GitHub default style. */
@import url("./${DEFAULT_THEME}.css");
EOF
    echo "      [OK] Default bridge created -> ${DEFAULT_THEME}"
    echo "           (Typora will automatically display ${DEFAULT_THEME} under GitHub theme)"
fi

echo
echo "============================================"
echo "           Installation completed!"
echo "============================================"
echo "Themes installed to: ${THEME_DIR}"
echo "Please restart Typora to apply changes."
echo
