#!/bin/sh
# Optional, run after editing favicon.svg. The normal build uses committed PNGs.
set -eu
cd "$(dirname "$0")/../docs"
for size in 16 32 96 180; do
  case $size in
    16|32) out=favicon-$size.png ;;
    96) out=favicon.png ;;
    180) out=apple-touch-icon.png ;;
  esac
  # At 16px align the two crests with the pixel grid. Apple applies its own mask.
  case $size in
    16) sed 's/stroke-width="4"/stroke-width="5"/;s/M9 51C27 40 37 60 55 49/M9 54C27 43 37 63 55 52/' favicon.svg ;;
    180) sed 's/rx="13"/rx="0"/' favicon.svg ;;
    *) cat favicon.svg ;;
  esac | inkscape --pipe -w "$size" -h "$size" --export-type=png --export-filename="$out"
done
