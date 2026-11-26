#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ---
# title: generate_all_contents
# description: contents_data 모듈의 ITEMS로 tracks/ 아래 README·main·test 스캐폴드를 만들고 4개 언어 구문을 전수 검증하는 생성기
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-06'
# updated_date: '2026-11-06'
# ---
"""
9 Software Engineering Classics All-Book Scaffold & Exercise Generator
`stoneCpp` 모델을 계승하여 9대 명저 162개 전 챕터의 실습 예제(README, main, test)를 전수 생성하고 검증합니다.
"""

import argparse
import importlib
import os
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict

from header_keep import keep_header

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACKS_DIR = os.path.join(ROOT_DIR, "tracks")

CONTENT_MODULES = [  # ---- 1
    "contents_data.content01_code_complete",
    "contents_data.content02_good_code",
    "contents_data.content03_refactoring2",
    "contents_data.content04_refactor_patterns",
    "contents_data.content05_legacy_code",
    "contents_data.content06_tdd",
    "contents_data.content07_unit_testing",
    "contents_data.content08_pragmatic_junit",
    "contents_data.content09_junit_action",
]


def load_all_items():
    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    doctree_src = os.path.abspath(os.path.join(scripts_dir, "..", "..", "doctree", "src"))
    for p in (scripts_dir, doctree_src):
        if os.path.isdir(p) and p not in sys.path:
            sys.path.insert(0, p)

    from doctree.pipeline.section_ir import load_raw_items

    all_items = []
    for mod_name in CONTENT_MODULES:
        txt_path = os.path.join(scripts_dir, *mod_name.split(".")) + ".txt"
        try:
            if os.path.isfile(txt_path):
                all_items.extend(load_raw_items(txt_path))
            else:
                mod = importlib.import_module(mod_name)
                items = getattr(mod, "ITEMS", [])
                all_items.extend(items)
        except Exception as e:
            print(f"[Error] Failed to load {mod_name}: {e}")
    return all_items


def get_file_names(lang: str):
    if lang == "cpp":
        return "main.cpp", "test.cpp", "cpp"
    elif lang == "ts":
        return "main.ts", "test.ts", "typescript"
    elif lang == "java":
        return "Main.java", "Test.java", "java"
    elif lang == "py":
        return "main.py", "test_main.py", "python"  # ---- 2
    return "main.txt", "test.txt", "text"


def make_readme(item: dict) -> str:
    book_title = item["book_title"]
    ch_title = item["chapter_title"]
    title = item["title"]
    concept = item["concept"].strip()
    target_code = item["target_code"].strip()
    test_code = item["test_code"].strip()
    lang = item["lang"]
    main_file, test_file, md_lang = get_file_names(lang)

    return f"""# {title}

> **도서**: `{book_title}`  
> **장/절**: `{ch_title}`  
> **실습 언어**: `{lang.upper()}`

---

## 1. 핵심 개념 및 설계 원리
{concept}

---

## 2. 목표 코드 (`{main_file}`)
```{md_lang}
{target_code}
```

---

## 3. 검증 단위 테스트 (`{test_file}`)
```{md_lang}
{test_code}
```

---

## 4. 실행 및 테스트 방법
통합 실행기를 통해 바로 실행할 수 있습니다:
```bash
# 목표 코드 실행
./scripts/run.sh tracks/{item['track_dir']}/{item['chapter_dir']}/{item['section_slug']}

# 단위 테스트 실행
./scripts/run.sh tracks/{item['track_dir']}/{item['chapter_dir']}/{item['section_slug']} --test
```
"""


def generate_all(force: bool = False):
    items = load_all_items()
    os.makedirs(TRACKS_DIR, exist_ok=True)

    book_index = defaultdict(lambda: {"title": "", "chapters": []})
    created = 0

    for item in items:
        t_dir = item["track_dir"]
        ch_dir = item["chapter_dir"]
        s_slug = item["section_slug"]
        folder = os.path.join(TRACKS_DIR, t_dir, ch_dir, s_slug)
        os.makedirs(folder, exist_ok=True)

        lang = item["lang"]
        main_name, test_name, _ = get_file_names(lang)

        readme_path = os.path.join(folder, "README.md")
        main_path = os.path.join(folder, main_name)
        test_path = os.path.join(folder, test_name)

        book_index[t_dir]["title"] = item["book_title"]
        book_index[t_dir]["chapters"].append((ch_dir, s_slug, item["title"], item["lang"]))

        # README.md
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(make_readme(item))

        # main.*
        if force or not os.path.exists(main_path):  # ---- 3
            main_text = keep_header(main_path, item["target_code"])
            with open(main_path, "w", encoding="utf-8") as f:
                f.write(main_text)

        # test.*
        if force or not os.path.exists(test_path):
            test_text = keep_header(test_path, item["test_code"])
            with open(test_path, "w", encoding="utf-8") as f:
                f.write(test_text)

        created += 1

    # tracks/README.md 색인 생성
    idx_path = os.path.join(TRACKS_DIR, "README.md")
    unique_chapters = set((item["track_dir"], item["chapter_num"]) for item in items)
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write("# 📚 9대 명저 전수 실습 트랙 색인 (Tracks Index)\n\n")
        f.write(f"소프트웨어 엔지니어링 9대 명저의 **총 {len(unique_chapters)}개 전 챕터 및 {len(items)}개 세부 절 실습 예제(이론/개념/원칙 포함 전수 구현)**가 수록되어 있습니다.\n\n")
        for t_dir in sorted(book_index.keys()):
            data = book_index[t_dir]
            f.write(f"## {data['title']} (`{t_dir}/`)\n\n")
            for ch_dir, s_slug, title, lang in data["chapters"]:
                f.write(f"- [{title}](./{t_dir}/{ch_dir}/{s_slug}/) — `[{lang.upper()}]`\n")
            f.write("\n")

    print(f"✅ 총 9권 도서 {created}개 전 챕터 실습 스캐폴드가 성공적으로 생성되었습니다!")
    print(f"📄 마스터 색인 파일: {idx_path}")


def verify_all():
    items = load_all_items()
    print(f"🔍 총 {len(items)}개 도서 챕터 예제의 다국어 유효성 전수 검사를 시작합니다...")

    success = 0
    fail = 0

    for item in items:
        lang = item["lang"]
        code = item["target_code"]
        name = f"[{lang.upper()}] {item['track_dir']}/{item['chapter_dir']}"

        try:
            if lang == "cpp":
                with tempfile.NamedTemporaryFile(suffix=".cpp", mode="w", delete=False) as tf:
                    tf.write(code)
                    tf_path = tf.name
                res = subprocess.run(["g++", "-std=c++17", "-fsyntax-only", tf_path],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                os.remove(tf_path)
                if res.returncode != 0: raise RuntimeError(res.stderr)

            elif lang == "ts":
                with tempfile.NamedTemporaryFile(suffix=".ts", mode="w", delete=False) as tf:
                    tf.write(code)
                    tf_path = tf.name
                node_bin = shutil.which("node") or "/opt/homebrew/bin/node"
                ts_node_bin = "/opt/homebrew/bin/ts-node" if os.path.exists("/opt/homebrew/bin/ts-node") else (shutil.which("ts-node") or "ts-node")
                cmd = [node_bin, ts_node_bin, "--transpile-only", tf_path] if os.path.exists(ts_node_bin) else ["ts-node", "--transpile-only", tf_path]  # ---- 4
                res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                os.remove(tf_path)
                if res.returncode != 0: raise RuntimeError(res.stderr)

            elif lang == "java":
                temp_dir = tempfile.mkdtemp()
                main_java = os.path.join(temp_dir, "Main.java")
                with open(main_java, "w", encoding="utf-8") as f:
                    f.write(code)
                javac_bin = "/opt/homebrew/opt/openjdk/bin/javac" if os.path.exists("/opt/homebrew/opt/openjdk/bin/javac") else (shutil.which("javac") or "javac")
                res = subprocess.run([javac_bin, "-encoding", "UTF-8", main_java],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                shutil.rmtree(temp_dir)
                if res.returncode != 0: raise RuntimeError(res.stderr)

            elif lang == "py":
                with tempfile.NamedTemporaryFile(suffix=".py", mode="w", delete=False) as tf:
                    tf.write(code)
                    tf_path = tf.name
                res = subprocess.run(["python3", "-m", "py_compile", tf_path],
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                os.remove(tf_path)
                if res.returncode != 0: raise RuntimeError(res.stderr)

            success += 1
            # 간결한 출력
            print(f"  [PASS] {name}")
        except Exception as e:
            print(f"  [FAIL] {name}: {e}")
            fail += 1

    print("\n==========================================")
    print(f"전수 검증 완료: 성공 {success}개 / 실패 {fail}개")
    if fail > 0:
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate exercises for all 9 books")
    parser.add_argument("--force", action="store_true", help="기존 파일을 강제로 덮어씁니다.")
    parser.add_argument("--verify", action="store_true", help="모든 언어(C++, TS, Java, Python) 코드의 컴파일/구문 유효성을 검증합니다.")
    args = parser.parse_args()

    if args.verify:
        verify_all()
    else:
        generate_all(force=args.force)

# ======== 노트 ========
# 1 데이터 모듈은 scripts/ 안의 contents_data 패키지
#   설명: load_all_items 가 scripts/ 를 sys.path 에 넣고 contents_data.content01~09 모듈의 ITEMS 를 모은다. import 에 실패한 모듈은 오류만 찍고 건너뛰므로 그 도서의 카타가 조용히 빠진다.
#   관련: scripts/validate_content_data.py (--compile 이 이 스크립트의 --verify 를 부른다)
# 2 언어별 파일 이름 규칙
#   설명: cpp·ts 는 main.* / test.*, java 는 Main.java / Test.java, py 는 main.py / test_main.py 다. 파이썬만 test_main.py 인 점이 다른 생성기(generate_missing_content_katas.py 의 test.py)와 다르다.
#   관련: scripts/generate_missing_content_katas.py, scripts/validate_content_data.py
# 3 README 는 항상, 코드는 --force 일 때만
#   설명: README.md 는 매번 다시 쓰고 main.*·test.* 는 이미 있으면 보존한다. 사용자가 손으로 고친 실습 코드를 지키려는 구조다. 쓰는 main.*·test.* 는 header_keep.keep_header 로 기존 source-header 헤더를 보존한다(헤더가 없으면 그대로 쓴다). tracks/README.md 색인과 각 도서 README.md 는 헤더 제외 대상이라 보존하지 않는다.
#   관련: scripts/header_keep.py
# 4 TypeScript 는 타입 검사를 하지 않는다
#   설명: ts-node --transpile-only 로 실행하므로 타입 오류는 못 잡고 변환·실행 오류만 잡는다. 같은 verify 에서 C++ 는 g++ -fsyntax-only, 파이썬은 py_compile, 자바는 Main.java 로 저장해 javac 한다. 모두 target_code 만 보며 test_code 는 검증하지 않는다.
#   개념: transpile-only
