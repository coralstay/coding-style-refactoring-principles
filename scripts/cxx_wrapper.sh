#!/usr/bin/env bash
# ---
# title: cxx_wrapper
# description: 소스의 [[snippet]]/@snippet 태그를 같은 길이의 공백으로 치환한 임시 복사본만 컴파일러에 넘기는 g++ 래퍼
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-06'
# ---
# ==============================================================================
# scripts/cxx_wrapper.sh
# 컴파일러 래퍼 스크립트 (CMake RULE_LAUNCH_COMPILE 및 scripts/run.sh 용)
# 소스 파일에 [[snippet]] / [[snippet(...)]] 또는 @snippet 태그가 있으면,
# 원본 파일은 그대로 보존한 채 컴파일러에게 넘기는 스트림에서만 동일 길이의 공백으로 치환하여
# 클래스/함수/템플릿 어디에 붙이든 줄 번호(Line)와 칸 번호(Column) 왜곡 없이 100% 컴파일되게 한다.
# ==============================================================================

set -euo pipefail

# 1. 빠른 경로(Fast path): 인자 중 snippet 태그가 포함된 소스 파일이 있는지 확인
needs_filter=0
for arg in "$@"; do
  case "$arg" in
    *.cpp|*.cc|*.cxx|*.c)
      if [ -f "$arg" ] && grep -Eq '(\[\[\s*snippet|@snippet)' "$arg" 2>/dev/null; then
        needs_filter=1
        break
      fi
      ;;
  esac
done

# 태그가 없는 일반 파일은 오버헤드 없이 즉시 원본 명령 실행
if [ "$needs_filter" -eq 0 ]; then
  exec "$@"  # ---- 1
fi

# 2. 태그가 포함된 파일이 있으면 임시 디렉토리에서 전처리 후 컴파일
tmp_dir="$(mktemp -d)"
cleanup() {
  rm -rf "$tmp_dir"
}
trap cleanup EXIT  # ---- 2

new_args=()
idx=0

for arg in "$@"; do
  case "$arg" in
    *.cpp|*.cc|*.cxx|*.c)
      if [ -f "$arg" ] && grep -Eq '(\[\[\s*snippet|@snippet)' "$arg" 2>/dev/null; then
        idx=$((idx + 1))
        src_dir="$(cd "$(dirname "$arg")" && pwd)"
        src_base="$(basename "$arg")"
        abs_src="$src_dir/$src_base"
        tmp_src="$tmp_dir/${idx}_${src_base}"

        # 원본 파일의 줄 번호/컬럼 번호/파일명을 디버거와 에러 메시지에서 100% 유지하기 위해
        # #line 1 "원본절대경로" 를 삽입하고, [[snippet(...)]] / @snippet(...) 을 동일 길이의 공백으로 치환
        python3 - "$abs_src" "$tmp_src" << 'PYEOF'  # ---- 3
import sys
import re

src_path, dst_path = sys.argv[1], sys.argv[2]
with open(src_path, 'r', encoding='utf-8', errors='replace') as f:
    content = f.read()

pattern = re.compile(
    r'(?:\[\[\s*snippet(?:\s*\((?:[^()\\]|\\.|"[^"]*"|\'[^\']*\')*\))?\s*\]\]'
    r'|@snippet(?:\s*\((?:[^()\\]|\\.|"[^"]*"|\'[^\']*\')*\))?)'
)
cleaned = pattern.sub(lambda m: re.sub(r'[^\n]', ' ', m.group(0)), content)

escaped_path = src_path.replace('\\', '\\\\').replace('"', '\\"')
with open(dst_path, 'w', encoding='utf-8') as f:
    f.write(f'#line 1 "{escaped_path}"\n')
    f.write(cleaned)
PYEOF

        # 원본 소스 폴더의 상대경로 #include "..." 가 정상 동작하도록 -I 추가
        new_args+=("-I$src_dir" "$tmp_src")  # ---- 4
      else
        new_args+=("$arg")
      fi
      ;;
    *)
      new_args+=("$arg")
      ;;
  esac
done

"${new_args[@]}"  # ---- 5

# ======== 노트 ========
# 1 태그 없는 파일은 exec로 통과
#   설명: .cpp/.cc/.cxx/.c 인자 중 [[snippet 또는 @snippet 이 든 파일이 없으면 임시 파일 없이 원래 명령으로 프로세스를 바꿔치기한다. 평소 빌드에 오버헤드를 주지 않는 빠른 경로다.
#   관련: scripts/run.sh (CXX_WRAPPER로 호출)
# 2 임시 디렉터리 정리
#   설명: 변환본을 둘 mktemp -d 디렉터리를 정상 종료든 컴파일 실패든 EXIT 트랩에서 지운다.
#   개념: trap EXIT
# 3 같은 길이의 공백으로 치환
#   설명: 아래 heredoc의 파이썬이 태그를 글자 수만큼의 공백(개행은 유지)으로 바꾸고 맨 앞에 `#line 1 "원본절대경로"` 를 넣는다. 그래서 컴파일러의 줄 번호·칸 번호·파일명이 원본과 어긋나지 않는다. 원본 파일은 건드리지 않는다.
#   개념: #line 지시자
# 4 원본 폴더를 -I로 추가
#   설명: 변환본이 임시 디렉터리에 있어서 `#include "..."` 상대 경로가 깨진다. 원본 폴더를 -I로 넘겨 같은 헤더를 찾게 한다.
# 5 변환된 인자로 컴파일러 실행
#   설명: 소스 인자만 변환본으로 바꾼 new_args를 마지막에 실행한다. exec가 아니라서 EXIT 트랩이 임시 디렉터리를 지울 수 있다.
