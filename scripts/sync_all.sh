#!/usr/bin/env bash
# ---
# title: sync_all
# description: 프론트매터 동기화, 목차 트리 검증, 메타데이터 검증, tips 스니펫·블로그 갱신을 4단계로 일괄 수행하는 마스터 동기화 파이프라인
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-06'
# ---
# ==============================================================================
# scripts/sync_all.sh
# Coding-style-refactoring-principles Master TOC & Scaffold Sync Pipeline
# (handcrafted-cpp 표준 4단계 폐쇄 루프 파이프라인)
#
# 목차 트리구조나 메타데이터 변경 시 전수 스캐폴드, 프론트매터, 색인을 일괄 갱신하고
# 8대 필수 얼개 블로그 포스트 및 다국어 실습 카타 무결성을 100% 기계적으로 강제 검증합니다.
#
# 실행 순서:
#   [Step 1/4] 말단 노드 파일 주석 프론트매터 동기화 (apply_file_frontmatter.py)
#   [Step 2/4] 동적 목차 트리 무결성 검증 (generate_tree_metadata.py & locate.py --tree)
#   [Step 3/4] 도서 원천 데이터/메타데이터 스키마 및 실습 카타 무결성 검증 (verify)
#   [Step 4/4] tips 스니펫/블로그 갱신 및 8대 필수 얼개 기계적 강제 검증 (export, export-blog, lint)
# ==============================================================================
set -euo pipefail
cd "$(dirname "$0")/.."  # ---- 1

echo "=============================================================================="
echo " 🔄 Coding-Style, Refactoring & Testing 마스터 동기화 파이프라인 (Master Sync)"
echo "=============================================================================="

PYTHON_BIN="python3"
if [ -x /usr/bin/python3 ]; then
  PYTHON_BIN="/usr/bin/python3"  # ---- 2
fi

# 1. 모든 말단 파일의 source-header 헤더 동기화 (옛 @file / @path 배너는 헤더로 변환)
echo -e "\n[Step 1/4] 말단 노드 파일 주석 프론트매터 동기화..."
"$PYTHON_BIN" scripts/apply_file_frontmatter.py  # ---- 3

# 2. 동적 목차 트리 출력 및 무결성 검증
echo -e "\n[Step 2/4] 동적 목차 트리 무결성 검증..."
"$PYTHON_BIN" scripts/generate_tree_metadata.py  # ---- 4
"$PYTHON_BIN" scripts/locate.py --tree > /dev/null

# 3. 도서 원천 데이터/메타데이터 스키마 및 무결성 기계적 강제 검증
echo -e "\n[Step 3/4] 도서 원천 데이터/메타데이터 스키마 및 실습 카타 무결성 검증..."
"$PYTHON_BIN" scripts/validate_content_data.py

# 4. tips 스니펫/블로그 갱신 및 검증
echo -e "\n[Step 4/4] tips 스니펫/블로그 갱신 및 검증..."
./scripts/snippets.sh --export
./scripts/snippets.sh --export-blog  # ---- 5
./scripts/snippets.sh --status

echo -e "\n✨ 목차, 메타데이터 스키마 무결성 및 tips 포스트 8대 얼개 규격 검증이 성공적으로 완료되었습니다!"

# ======== 노트 ========
# 1 저장소 루트 기준
#   설명: 스크립트 위치의 부모로 이동해 이후 scripts/..., ./scripts/... 상대 경로가 어느 cwd 에서 불러도 같게 풀린다.
# 2 시스템 python3 우선
#   설명: /usr/bin/python3 가 실행 가능하면 PATH 의 python3 대신 그것을 쓴다. 없으면 PATH 의 python3 이다.
# 3 단계 1 은 파일을 고쳐 쓴다
#   설명: apply_file_frontmatter.py 는 검증만 하는 게 아니라 실습 파일 상단의 헤더를 동기화하며 파일을 고쳐 쓴다. set -e 라서 이 단계가 실패하면 파이프라인이 멈춘다.
#   관련: scripts/apply_file_frontmatter.py
# 4 단계 2 는 docs/ 와 목차 원본이 필요
#   설명: generate_tree_metadata.py 는 contents-overview-tocs.md 를 읽어 docs/TREE_METADATA.json·.md 를 쓴다. 단계 3 의 validate_content_data.py 도 docs/ 의 JSON 을 요구하므로 이 입력이 없으면 파이프라인이 실패한다.
#   관련: scripts/generate_tree_metadata.py, scripts/validate_content_data.py
# 5 tips 산출물 재생성
#   설명: --export 와 --export-blog 는 tips/snippets.md 와 tips/posts/*.md 를 다시 만드는 단계다. 다만 snippets.sh 는 doctree 가 있으면 doctree 에, 없으면 grep 에 넘길 뿐 snippets.py 를 부르지 않는다. snippets.py 가 파일을 새로 쓰는 경로(export_markdown, export_blog_posts)는 파일 맨 위에 헤더를 만들지 않으므로, 그 경로가 실행되면 손으로 단 source-header 헤더가 사라진다.
#   관련: scripts/snippets.sh, scripts/snippets.py
