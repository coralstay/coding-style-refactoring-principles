#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ---
# title: apply_file_frontmatter
# description: practice 하위 파일의 옛 @file 배너를 지우고 source-header 헤더를 멱등하게 써 넣는 생성기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-12'
# ---
"""
scripts/apply_file_frontmatter.py
practice/ 하위 말단 노드 파일(C/C++, TypeScript, Java, JavaScript, Python, Shell, Markdown)의
상단에 source-header 헤더(YAML 프론트매터: title=저장소 기준 전체 경로, description=참고 도서명,
license AGPL-3.0-only 등)를 일괄 생성/갱신합니다. 옛 @file/@path/@book 배너는 헤더로
변환합니다(@path -> title, @book -> description, @file 이 파일 이름과 다르면 [설계 메모]로 보존).
다시 돌려도 결과가 같고(멱등), 이미 있는 헤더의 created/updated 날짜는 보존합니다.

제외 대상은 .source-header.json 과 같다: README.md, practice/**/main.*(학습자가 직접 타이핑하는
파일이라 옛 배너가 있어도 그대로 둔다), 점으로 시작하는 디렉터리(.skeleton 등).
tracks/ 는 practice/ 를 가리키는 심볼릭 링크라 따로 걷지 않는다(같은 파일을 두 번 쓰지 않으려고).
"""

import os
import re
import sys
from datetime import date
from pathlib import Path
from typing import Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
PRACTICE_DIR = (REPO_ROOT / "practice").resolve()

EXT_SLASH = {".cpp", ".c", ".cc", ".h", ".hpp", ".cppm", ".ts", ".java", ".js"}
EXT_HASH = {".py", ".sh"}
EXT_MD = {".md"}

BOOK_TITLES = {
    "01_code_complete": "《Code Complete 2판》(Steve McConnell 저, 정보문화사)",
    "02_good_code_bad_code": "《굿 코드, 배드 코드》(Tom Long 저, 위키북스)",
    "03_refactoring_2nd": "《리팩터링 2판》(Martin Fowler 저, 한빛미디어)",
    "04_refactoring_to_patterns": "《패턴을 활용한 리팩터링》(Joshua Kerievsky 저, 인사이트)",
    "05_legacy_code": "《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)",
    "06_tdd": "《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)",
    "07_unit_testing": "《단위 테스트: 생산성과 품질을 위한 단위 테스트 원칙과 패턴》(Vladimir Khorikov 저, 에이콘)",
    "08_pragmatic_unit_testing": "《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)",
    "09_junit_in_action": "《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)",
    "10_refactoring_katas": "《소프트웨어 공학 4대 도메인 실전 카타 뱅크》(4-File Formula)",
}


def get_book_title(rel_path: Path) -> str:
    """practice 기준 상대 경로에서 참고 도서명을 반환합니다."""
    parts = rel_path.parts
    if parts:
        return BOOK_TITLES.get(parts[0], "소프트웨어 공학 9대 명저 실습 트랙")
    return "Coding-Style, Refactoring & Testing Curriculum"


def is_excluded(rel_path: Path) -> bool:
    """.source-header.json 의 제외 대상(README.md, practice/**/main.*)과 같은 규칙. 대소문자를 가린다."""
    name = rel_path.name
    return name == "README.md" or name.startswith("main.") or any(s.startswith(".") for s in rel_path.parts[:-1])


def strip_existing_banner(content: str, ext: str) -> Tuple[Optional[str], str]:
    """맨 앞의 옛 @file/@path/@book 배너를 제거하고 (배너의 @file 값 또는 None, 나머지)를 반환합니다."""
    if ext in EXT_SLASH:
        pattern = re.compile(r"\A\s*// =+[ \t]*\n((?:[ \t]*// @[^\n]*\n)+)[ \t]*// =+[ \t]*\n\n?")
    elif ext in EXT_HASH:
        pattern = re.compile(r"\A\s*# =+[ \t]*\n((?:[ \t]*# @[^\n]*\n)+)[ \t]*# =+[ \t]*\n\n?")
    elif ext in EXT_MD:
        pattern = re.compile(r"\A\s*<!--[ \t]*\n=+[ \t]*\n((?:@[^\n]*\n)+)=+[ \t]*\n-->[ \t]*\n\n?")
    else:
        return None, content
    m = pattern.match(content)
    if not m:
        return None, content
    fm = re.search(r"@file:[ \t]*([^\n]*)", m.group(1))
    return (fm.group(1).strip() if fm else ""), content[m.end():]


AUTHORS = "[coralstay]"
LICENSE_ID = "AGPL-3.0-only"


def today_iso() -> str:
    """새 헤더의 created_date/updated_date 기본값 (테스트에서 바꿔 끼운다)."""
    return date.today().isoformat()


def yaml_scalar(value: str) -> str:
    """YAML 한 줄 스칼라. ': ' · ' #' · 앞머리 특수문자가 있으면 큰따옴표로 감싼다."""
    needs_quote = (
        value == ""
        or ": " in value
        or " #" in value
        or value[0] in "[]{}&*!|>'\"%@`#-?,"
        or value != value.strip()
    )
    if needs_quote:
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return value


def comment_prefix(ext: str) -> str:
    """헤더 줄 접두사. 마크다운은 접두사가 없는 1번 줄 --- 블록이다."""
    if ext in EXT_SLASH:
        return "//"
    if ext in EXT_HASH:
        return "#"
    return ""


def split_leading_lines(content: str, ext: str) -> Tuple[str, str]:
    """py/sh 의 shebang·encoding 줄을 떼어 낸다. 헤더는 그 다음에 온다."""
    if ext not in EXT_HASH:
        return "", content
    lead = []
    rest = content
    while rest:
        line, _, tail = rest.partition("\n")
        is_shebang = not lead and line.startswith("#!")
        is_coding = bool(lead) and len(lead) < 2 and re.match(r"^#.*coding[:=]\s*[-\w.]+", line)
        if not (is_shebang or is_coding):
            break
        lead.append(line)
        rest = tail
    return "".join(f"{line}\n" for line in lead), rest


def read_existing_header(body: str, ext: str) -> Tuple[dict, Optional[str], str]:
    """맨 앞이 이 생성기가 만든 헤더(title 이 practice/ 경로)면 (기존 날짜, 기존 설계 메모 줄, 헤더를 뺀 나머지).

    아니면 ({}, None, body). 재실행해도 created/updated 와 설계 메모를 보존해 멱등으로 만든다."""
    p = comment_prefix(ext)
    lines = body.split("\n")
    open_line = f"{p} ---" if p else "---"
    if not lines or lines[0] != open_line:
        return {}, None, body
    end = None
    for i in range(1, len(lines)):
        if lines[i] == open_line:
            end = i
            break
        if p and not lines[i].startswith(p):
            return {}, None, body
    if end is None:
        return {}, None, body
    fields = {}
    for line in lines[1:end]:
        text = line[len(p):].lstrip() if p else line
        m = re.match(r"^(title|created_date|updated_date):\s*(.*)$", text)
        if m:
            fields[m.group(1)] = m.group(2).strip().strip("'\"")
    if not fields.get("title", "").startswith("practice/"):
        return {}, None, body
    i = end + 1
    memo = None
    memo_open = f"{p} [설계 메모]" if p else "<!-- [설계 메모]"
    if i < len(lines) and lines[i].startswith(memo_open):
        memo = lines[i]
        i += 1
    if i < len(lines) and lines[i] == "":
        i += 1
    return fields, memo, "\n".join(lines[i:])


def build_header(ext: str, repo_path: str, book_title: str, created: str, updated: str, memo: Optional[str]) -> str:
    """source-header 헤더 (+ 있으면 [설계 메모] 줄). @path -> title, @book -> description.

    source-header README '기존 주석 변환': @file 이 @path 의 마지막 이름과 같으면 title 에 이미 있으므로
    적지 않고, 다르면 닫는 --- 뒤 [설계 메모]에 옮긴다. memo 는 완성된 한 줄(또는 None)."""
    p = comment_prefix(ext)
    rows = [
        "---",
        f"title: {yaml_scalar(repo_path)}",
        f"description: {yaml_scalar(book_title)}",
        f"authors: {AUTHORS}",
        f"license: {LICENSE_ID}",
        "status: draft",
        f"created_date: '{created}'",
        f"updated_date: '{updated}'",
        "---",
    ]
    out = "".join(f"{p} {r}\n" if p else f"{r}\n" for r in rows)
    return out + (memo + "\n" if memo else "")


def make_memo(ext: str, file_id: str) -> str:
    if comment_prefix(ext):
        return f"{comment_prefix(ext)} [설계 메모] 식별자(@file): {file_id}"
    return f"<!-- [설계 메모] 식별자(@file): {file_id} -->"


def process_file(file_path: Path) -> bool:
    ext = file_path.suffix.lower()
    if ext not in (EXT_SLASH | EXT_HASH | EXT_MD):
        return False

    abs_file = file_path.resolve()
    try:
        rel_path = abs_file.relative_to(PRACTICE_DIR)
    except ValueError:
        return False
    if is_excluded(rel_path):
        return False
    try:
        content = abs_file.read_text(encoding="utf-8")
    except Exception as e:
        print(f"[WARN] Failed to read {abs_file}: {e}", file=sys.stderr)
        return False

    repo_path = f"practice/{rel_path.as_posix()}"
    book_title = get_book_title(rel_path)

    # shebang/encoding 줄 -> (이미 있는 헤더 | 옛 배너) 제거 -> 새 source-header 헤더
    lead, rest = split_leading_lines(content, ext)
    existing, memo, rest = read_existing_header(rest, ext)
    if not existing:
        old_id, rest = strip_existing_banner(rest, ext)
        if old_id and old_id != rel_path.name:
            memo = make_memo(ext, old_id)
    today = today_iso()
    created = existing.get("created_date") or today
    updated = existing.get("updated_date") or today
    header = build_header(ext, repo_path, book_title, created, updated, memo)
    body = rest.lstrip("\n")
    new_content = lead + header + ("\n" + body if body else "")

    if new_content != content:
        prev_mode = abs_file.stat().st_mode & 0o777
        if not (prev_mode & 0o200):
            abs_file.chmod(0o644)
        abs_file.write_text(new_content, encoding="utf-8")
        abs_file.chmod(prev_mode)
        return True
    return False


def main():
    if not PRACTICE_DIR.exists():
        print(f"Error: {PRACTICE_DIR} not found.", file=sys.stderr)
        sys.exit(1)

    print("🔄 옛 @file 배너를 source-header 헤더로 정규화하고 참고 도서명을 반영합니다...")
    print(f"🔍 대상 경로: {PRACTICE_DIR}")
    total_scanned = 0
    total_updated = 0

    for root, dirs, files in os.walk(PRACTICE_DIR):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "assets"]
        for f in sorted(files):
            total_scanned += 1
            if process_file(Path(root) / f):
                total_updated += 1

    print("✨ 프론트매터 재작성 완료!")
    print(f"📊 스캔 파일 수: {total_scanned}개")
    print(f"📝 업데이트 파일 수: {total_updated}개")


if __name__ == "__main__":
    main()
