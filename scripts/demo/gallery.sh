#!/bin/sh
# Typeset the policy row on the approved public gallery artwork only.
set -eu
cd "$(dirname "$0")/../.."
base=2f03094aa09d716452c90102cd42025610e60f0dbc2d54d02017b9b57f414896
font=$(fc-match 'Noto Sans:style=SemiBold' -f '%{file}')
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

gallery() {
    type=$1 number=$2 baseline=$3 large=$4
    if [ "$baseline" != "-" ]; then
        file=docs/images/card-$type.png
        git show "$base:$file" > "$tmp/base.png"
        # Extend a clean strip of the tinted panel beneath the new value.
        magick "$tmp/base.png" \
          \( +clone -crop "52x1+283+$((baseline + 4))" +repage -scale '52x19!' \) \
          -geometry "+283+$((baseline - 15))" -composite \
          -font "$font" -pointsize 16 -fill '#171922' \
          -annotate "+249+$baseline" "$number" -strip "$file"
    fi
    file=docs/images/widget-$type.png
    git show "$base:$file" > "$tmp/base.png"
    # Move the original copy glyph to the right of the longer label.
    magick "$tmp/base.png" \
      \( +clone -crop "44x34+176+$((large - 29))" +repage -write mpr:copy +delete \) \
      \( +clone -crop "152x1+68+$((large + 7))" +repage -scale '152x36!' \) \
      -geometry "+68+$((large - 30))" -composite \
      mpr:copy -geometry "+246+$((large - 29))" -composite \
      -font "$font" -pointsize 32 -fill '#171922' \
      -annotate "+72+$large" "$number" -strip "$file"
}

gallery health DEMO-789 312 468
gallery car DEMO-118 321 504
gallery travel DEMO-204 321 504
gallery home DEMO-203 - 468
