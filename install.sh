#!/usr/bin/env bash
# Rende catalogo e skill disponibili in tutti i progetti. Si può rieseguire.
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="$HOME/.claude"
START="<!-- claude-skills:inizio -->"
END="<!-- claude-skills:fine -->"
mkdir -p "$DEST/skills"

# Toglie i collegamenti alle skill eliminate o rinominate in questo repository.
for l in "$DEST"/skills/*; do
  case "$(readlink "$l")" in
    "$DIR"/skills/*) [ -f "$l/SKILL.md" ] || rm "$l" ;;
  esac
done

for s in "$DIR"/skills/*/; do
  [ -d "$s" ] || continue
  s="${s%/}"
  name="$(basename "$s")"
  target="$DEST/skills/$name"
  if [ ! -f "$s/SKILL.md" ]; then
    echo "Salto $name: manca SKILL.md" >&2
  elif [ ! -e "$target" ]; then
    ln -sfn "$s" "$target"
  elif [ "$(readlink "$target")" != "$s" ]; then
    echo "Salto $name: esiste già una skill con questo nome" >&2
  fi
done

# Sostituisce solo il proprio blocco e conserva il resto del file.
# Se la riga di fine manca si ferma, per non cancellare testo dell'utente.
[ -e "$DEST/CLAUDE.md" ] || touch "$DEST/CLAUDE.md"
tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT
if ! awk -v a="$START" -v b="$END" '
  { k = $0; sub(/\r$/, "", k) }
  k == a { x = 1 }
  !x { print }
  k == b { x = 0 }
  END { exit x }
' "$DEST/CLAUDE.md" > "$tmp"; then
  echo "Non aggiorno $DEST/CLAUDE.md: manca la riga $END. Ripristinala e riesegui." >&2
  exit 1
fi
{ echo "$START"; sed "s|__DIR__|$DIR|g" "$DIR/ISTRUZIONI.md" | awk 1; echo "$END"; } >> "$tmp"
# Riscrive solo se serve: più sessioni possono eseguire lo script insieme.
cmp -s "$tmp" "$DEST/CLAUDE.md" || cat "$tmp" > "$DEST/CLAUDE.md"
echo "Catalogo installato da $DIR"
