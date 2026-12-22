#!/usr/bin/env bash
# Rende catalogo e skill disponibili in tutti i progetti. Si può rieseguire.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="$HOME/.claude"
START="<!-- claude-skills:inizio -->"
END="<!-- claude-skills:fine -->"
mkdir -p "$DEST/skills"

for s in "$DIR"/skills/*/; do
  [ -f "$s/SKILL.md" ] || continue
  target="$DEST/skills/$(basename "$s")"
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    echo "Salto $(basename "$s"): esiste già una skill con questo nome" >&2
    continue
  fi
  ln -sfn "${s%/}" "$target"
done

# Sostituisce solo il proprio blocco e conserva il resto del file.
touch "$DEST/CLAUDE.md"
tmp="$(mktemp)"
awk -v a="$START" -v b="$END" '$0==a{x=1} !x{print} $0==b{x=0}' "$DEST/CLAUDE.md" > "$tmp"
{ echo "$START"; sed "s|__DIR__|$DIR|g" "$DIR/ISTRUZIONI.md"; echo "$END"; } >> "$tmp"
cat "$tmp" > "$DEST/CLAUDE.md"
rm -f "$tmp"
echo "Catalogo installato da $DIR"
