#!/usr/bin/env bash
# Downloads the open-licence (SIL OFL) fonts the identity document is built from
# into ./fonts under plain names. Run from the source/ folder.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p fonts
BASE="https://raw.githubusercontent.com/google/fonts/main/ofl"
get() { # family-folder  remote-file  local-name
  curl -fsSL "$BASE/$1/$(python3 -c 'import sys,urllib.parse as u;print(u.quote(sys.argv[1]))' "$2")" -o "fonts/$3"
}
get inter          "Inter[opsz,wght].ttf"                      Inter.ttf
get manrope        "Manrope[wght].ttf"                         Manrope.ttf
get plusjakartasans "PlusJakartaSans[wght].ttf"                PlusJakartaSans.ttf
get sora           "Sora[wght].ttf"                            Sora.ttf
get hankengrotesk "HankenGrotesk[wght].ttf" HankenGrotesk.ttf
get outfit         "Outfit[wght].ttf"                          Outfit.ttf
get fraunces       "Fraunces[SOFT,WONK,opsz,wght].ttf"         Fraunces.ttf
get ibmplexmono    "IBMPlexMono-Regular.ttf"                   IBMPlexMono-Regular.ttf
get ibmplexmono    "IBMPlexMono-Medium.ttf"                    IBMPlexMono-Medium.ttf
echo "fonts ready in $(pwd)/fonts"
