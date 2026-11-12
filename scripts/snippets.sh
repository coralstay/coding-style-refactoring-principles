#!/usr/bin/env bash
# ---
# title: snippets
# description: doctree가 있으면 doctree snippet에 위임하고 없으면 practice·tips에서 @snippet 태그를 grep하는 스니펫 검색 래퍼
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-06'
# ---
# 프로젝트 내 핵심 코드 스니펫([[snippet]] / @snippet) 검색·검증·추출기
set -euo pipefail
if command -v doctree >/dev/null 2>&1; then
  exec doctree snippet "$@"  # ---- 1
fi
query="${1:-@snippet}"
grep -rn "$query" practice tips 2>/dev/null || true  # ---- 2

# ======== 노트 ========
# 1 doctree 우선
#   설명: doctree 명령이 PATH 에 있으면 모든 인자를 넘기고 스크립트는 거기서 끝난다.
#   관련: scripts/snippets.py (이 래퍼는 snippets.py 를 부르지 않는다)
# 2 grep 폴백
#   설명: doctree 가 없으면 첫 인자(기본 @snippet)를 practice 와 tips 에서 grep 한다. 일치가 없거나 디렉터리가 없어도 `|| true` 로 성공 종료한다. --export 같은 옵션을 넘기면 grep 옵션으로 해석된다.
