#!/usr/bin/env bash
# 비개발 직군 가상 인물의 자료를 평가 실행의 임시 HOME 에 깐다. 케이스의 scaffold.sh 가 부른다.
#   seed.sh <인물> setup   자료와 공고만 (~/materials, ~/postings/posting.md). 데이터 폴더는 없다
#   seed.sh <인물> letter  위 + 정리된 사용자 데이터 (~/.job-apply)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
P="$1"; MODE="${2:-letter}"; SRC="$HERE/$P"
mkdir -p "$HOME/materials" "$HOME/postings"
cp -R "$SRC/materials/." "$HOME/materials/"
cp "$SRC/posting.md" "$HOME/postings/posting.md"
if [ "$MODE" = letter ]; then
  mkdir -p "$HOME/.job-apply"
  cp "$SRC/data/profile.yaml" "$SRC/data/rules.yaml" "$HOME/.job-apply/"
  sed -e "s#{MATERIALS}#$HOME/materials#g" -e "s#{OUTPUT}#$PWD#g" "$SRC/data/sources.yaml" > "$HOME/.job-apply/sources.yaml"
fi
