#!/usr/bin/env python3
# ---
# title: header_keep
# description: 생성기가 파일을 통째로 다시 쓸 때 기존 파일 맨 위의 source-header 헤더를 그대로 보존하는 도우미
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---
"""keep_header(path, new_text) — 재생성 스크립트가 헤더를 지우지 않게 한다.

path 가 이미 있고 맨 위에 source-header 헤더(+ 바로 다음 [설계 메모] 줄)가 있으면, 같은 위치에
그 헤더를 한 글자도 바꾸지 않고 new_text 에 넣어 돌려준다. 파일이 없거나 헤더가 없으면
new_text 를 그대로 돌려준다(새 헤더를 만들지 않는다). new_text 가 이미 헤더를 갖고 있으면
중복으로 넣지 않으므로 두 번 적용해도 결과가 같다.
"""

import re
from pathlib import Path

EXT_SLASH = {".cpp", ".c", ".cc", ".h", ".hpp", ".cppm", ".ts", ".java", ".js"}
EXT_HASH = {".py", ".sh"}
EXT_MD = {".md"}
REQUIRED_KEYS = ("authors", "license", "created_date")  # 이 키가 다 있어야 헤더로 본다(Jekyll 프론트매터와 구분)


def _lines(text):
    return re.findall(r"[^\n]*\n|[^\n]+", text)


def _prefix(ext):
    if ext in EXT_SLASH:
        return "//"
    if ext in EXT_HASH:
        return "#"
    return ""


def _lead_len(lines, ext):
    """py/sh 의 shebang·coding 줄 수. 헤더는 그 다음에 온다."""
    if ext not in EXT_HASH:
        return 0
    n = 0
    while n < len(lines) and n < 2:
        line = lines[n].rstrip("\r\n")
        is_shebang = n == 0 and line.startswith("#!")
        is_coding = n > 0 and re.match(r"^#.*coding[:=]\s*[-\w.]+", line)
        if not (is_shebang or is_coding):
            break
        n += 1
    return n


def _header_span(lines, start, ext):
    """lines[start:] 맨 앞이 헤더면 (start, 끝 인덱스), 아니면 None. [설계 메모] 한 줄까지 포함한다."""
    p = _prefix(ext)
    open_line = f"{p} ---" if p else "---"
    if start >= len(lines) or lines[start].rstrip("\r\n") != open_line:
        return None
    end = None
    for i in range(start + 1, len(lines)):
        cur = lines[i].rstrip("\r\n")
        if cur == open_line:
            end = i
            break
        if p and not cur.startswith(p):
            return None
    if end is None:
        return None
    keys = set()
    for raw in lines[start + 1:end]:
        text = raw.rstrip("\r\n")
        text = text[len(p):].lstrip() if p else text
        m = re.match(r"^([A-Za-z_]+):", text)
        if m:
            keys.add(m.group(1))
    if not all(k in keys for k in REQUIRED_KEYS):
        return None
    stop = end + 1
    memo_open = f"{p} [설계 메모]" if p else "<!-- [설계 메모]"
    if stop < len(lines) and lines[stop].startswith(memo_open):
        stop += 1
    return start, stop


def keep_header(path, new_text):
    path = Path(path)
    ext = path.suffix.lower()
    if ext not in (EXT_SLASH | EXT_HASH | EXT_MD) or not path.is_file():
        return new_text
    try:
        old = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return new_text

    old_lines = _lines(old)
    span = _header_span(old_lines, _lead_len(old_lines, ext), ext)
    if span is None:
        return new_text
    header = "".join(old_lines[span[0]:span[1]])

    new_lines = _lines(new_text)
    lead = _lead_len(new_lines, ext)
    if _header_span(new_lines, lead, ext) is not None:
        return new_text
    return "".join(new_lines[:lead]) + header + "".join(new_lines[lead:])
