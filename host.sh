#!/bin/bash
# Puts ONE finished video on the 'latest-video' branch (replacing the last one, so the repo stays small) and prints its public link.
set -e; cd "$(dirname "$0")"; n=$1; f=out/$n.mp4; [ -s "$f" ]
u=$(git remote get-url origin); t=$(mktemp -d); cp "$f" "$t/$n.mp4"; git config user.name >/dev/null || git config --global user.name "Okechukwu011"; git config user.email >/dev/null || git config --global user.email "Okechukwu011@users.noreply.github.com"
cd "$t"; git init -q -b latest-video; git add .; git commit -qm "Latest video: $n"; git push -qf "$u" latest-video
echo "https://raw.githubusercontent.com/Okechukwu011/history-shorts/latest-video/$n.mp4"
