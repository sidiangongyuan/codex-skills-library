#!/bin/sh
# Build, clean and render a deck for checking.
# usage: sh render.sh WORKDIR [BUILD_SCRIPT] [DPI]
#   WORKDIR       folder with node_modules (pptxgenjs) and the build script
#   BUILD_SCRIPT  default build.js; it must write raw.pptx in WORKDIR
#   DPI           page images, default 100
# Writes WORKDIR/talk.pptx, WORKDIR/out/talk.pdf, WORKDIR/out/p-NN.png and
# contact sheets WORKDIR/out/sheet-N.png, then prints the timing totals of the notes.
# Previews use Carlito for Calibri and Noto Sans CJK SC for DengXian; the delivered
# pptx names Calibri and DengXian. Only these outputs are replaced in out/; other
# files there stay (still keep review copies elsewhere, named by round).
SKILL=$(cd "$(dirname "$0")/.." && pwd)
W=$(cd "$1" && pwd) || exit 1
B=${2:-build.js}
DPI=${3:-100}
cd "$W" || exit 1
node "$B" raw.pptx || exit 1
python3 "$SKILL/scripts/clean.py" raw.pptx talk.pptx || exit 1
cat > "$W/.fonts.conf" <<EOF
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <include ignore_missing="yes">/etc/fonts/fonts.conf</include>
  <dir>$SKILL/fonts</dir>
  <alias binding="same"><family>Calibri</family><prefer><family>Carlito</family></prefer></alias>
  <alias binding="same"><family>DengXian</family><prefer><family>Noto Sans CJK SC</family></prefer></alias>
  <alias binding="same"><family>等线</family><prefer><family>Noto Sans CJK SC</family></prefer></alias>
  <alias binding="same"><family>Microsoft YaHei</family><prefer><family>Noto Sans CJK SC</family></prefer></alias>
</fontconfig>
EOF
mkdir -p out
rm -f out/talk.pdf out/p-*.png out/sheet-*.png out/soffice.log
mkdir -p "$W/.lohome"
FONTCONFIG_FILE="$W/.fonts.conf" HOME="$W/.lohome" soffice --headless --convert-to pdf --outdir out talk.pptx > out/soffice.log 2>&1
[ -s out/talk.pdf ] || { echo "LibreOffice did not write out/talk.pdf; see out/soffice.log"; exit 1; }
echo "pages: $(pdfinfo out/talk.pdf | awk '/^Pages/{print $2}')"
pdftoppm -r "$DPI" -png out/talk.pdf out/p
python3 "$SKILL/scripts/sheet.py" out out/sheet
python3 "$SKILL/scripts/notes_timing.py" talk.pptx --quiet
