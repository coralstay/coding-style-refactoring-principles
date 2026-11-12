#!/usr/bin/env bash
# ---
# title: reset
# description: 실습 폴더의 main.*·test.* 를 .skeleton/ 초기 스켈레톤으로 덮어써 복원하는 리셋 도구
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-06'
# ---
# 실습 과제(main.* / test.*)를 초기 스켈레톤(.skeleton/) 상태로 복원하는 리셋 도구
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "사용법: $0 <실습_폴더_경로>" >&2
  exit 1
fi

target="$1"
if [ ! -e "$target" ] && [ -e "practice/$target" ]; then  # ---- 1
  target="practice/$target"
fi

if [ ! -d "$target" ]; then
  echo "실습 디렉토리를 찾을 수 없습니다: $target" >&2
  exit 1
fi

reset_kata_dir() {
  local kdir="$1"
  local skel="$kdir/.skeleton"
  [ -d "$skel" ] || return 0
  for src in "$skel"/*; do
    [ -f "$src" ] || continue
    local base
    base="$(basename "$src")"
    cp -f "$src" "$kdir/$base"  # ---- 2
    chmod 644 "$kdir/$base"
  done
  echo "초기화 완료: $kdir"
}

if [ -d "$target/.skeleton" ]; then
  reset_kata_dir "$target"
else
  find "$target" -type d -name ".skeleton" | sort | while read -r sdir; do  # ---- 3
    reset_kata_dir "$(dirname "$sdir")"
  done
fi

# ======== 노트 ========
# 1 practice/ 접두사 보정
#   설명: 경로가 그대로 없고 practice/<경로> 가 있으면 그쪽을 쓴다. 상대 경로이므로 저장소 루트에서 불러야 한다.
# 2 확인 없이 덮어쓴다
#   설명: .skeleton/ 의 파일을 카타 폴더에 cp -f 로 덮어쓰고 chmod 644 를 건다. 사용자가 손으로 고친 main.*·test.* 는 되돌릴 수 없다. .skeleton 에 없는 파일은 건드리지 않는다.
# 3 하위 .skeleton 일괄 탐색
#   설명: 대상 자신에게 .skeleton 이 없으면 아래를 재귀로 찾아 정렬한 순서대로 각 카타 폴더를 복원한다. 폴더 한 개를 주든 파트 전체를 주든 같은 함수로 처리한다.
