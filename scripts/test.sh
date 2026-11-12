#!/usr/bin/env bash
# ---
# title: test
# description: 예제 폴더 하나를 run.sh --test 로 넘겨 단위 테스트만 실행하는 전용 실행기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-06'
# ---
# ==============================================================================
# 단위 테스트 전용 실행기 (Dedicated Test Runner)
# C++, TypeScript, Java, Python 예제의 test.* 파일을 자동으로 빌드 및 실행합니다.
#
# 사용법:
#   ./scripts/test.sh <예제_폴더_경로>
#   예: ./scripts/test.sh tracks/01_code_complete/01_welcome_to_construction/1.1_definition_of_construction
# ==============================================================================
set -euo pipefail
SCRIPTS_DIR="$(cd "$(dirname "$0")" && pwd)"  # ---- 1

if [ "$#" -lt 1 ]; then
  echo "사용법: $0 <예제_폴더_경로>" >&2
  echo "예시: $0 tracks/01_code_complete/01_welcome_to_construction/1.1_definition_of_construction" >&2
  exit 1
fi

exec "$SCRIPTS_DIR/run.sh" "$1" --test  # ---- 2

# ======== 노트 ========
# 1 절대 경로로 scripts 디렉터리 확정
#   설명: run.sh 를 절대 경로로 부르기 위한 값이다. run.sh 는 예제 폴더로 cd 한 뒤 $0 의 dirname 으로 cxx_wrapper.sh 를 찾으므로 절대 경로여야 래퍼가 발견된다.
#   관련: scripts/run.sh
# 2 첫 인자만 전달
#   설명: 테스트 모드는 run.sh 의 --test 로 켜고, 폴더 인자 $1 하나만 넘긴다. 두 번째 이후 인자는 버려진다.
