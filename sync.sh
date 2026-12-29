#!/usr/bin/env bash
set -euo pipefail

source_dir=${1:?Pass the path to the dotfiles checkout}/home
dest=$(mktemp --directory)
trap 'rm -rf "$dest"' EXIT
pi=$dest/.config/pi

env -i HOME="$dest" PATH="$PATH" chezmoi --source "$source_dir" --destination "$dest" \
	apply --exclude scripts --parent-dirs "$pi/skills" "$pi/AGENTS.md"

mkdir "$dest/skills"
shopt -s globstar
for manifest in "$pi"/skills/**/SKILL.md; do
	skill=${manifest%/SKILL.md}
	mv --no-target-directory "$skill" "$dest/skills/${skill##*/}"
done

python3 split-instructions.py "$pi/AGENTS.md" "$dest/instructions" >"$dest/hooks.json"
rsync --recursive --checksum --delete "$dest/skills/" plugin/skills/
rsync --recursive --checksum --delete "$dest/instructions/" plugin/instructions/
cp "$dest/hooks.json" plugin/hooks/hooks.json
