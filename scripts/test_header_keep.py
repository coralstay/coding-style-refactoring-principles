#!/usr/bin/env python3
# ---
# title: test_header_keep
# description: header_keep.keep_header 가 기존 source-header 헤더를 보존하고 멱등인지 확인하는 unittest
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---
"""header_keep.keep_header 의 자체 점검 (표준 라이브러리 unittest만 쓴다).

실행: python3 scripts/test_header_keep.py
"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_module():
    spec = importlib.util.spec_from_file_location("header_keep", HERE / "header_keep.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def header_lines(prefix):
    rows = [
        "---",
        "title: sample",
        "description: 예시 파일",
        "authors: [coralstay]",
        "license: AGPL-3.0-only",
        "status: draft",
        "created_date: '2026-11-06'",
        "updated_date: '2026-11-06'",
        "---",
    ]
    return "".join(f"{prefix} {r}\n" if prefix else f"{r}\n" for r in rows)


CASES = {  # 확장자 -> (주석 접두사, 새 내용)
    "md": ("", "# 제목\n\n본문\n"),
    "py": ("#", '"""독스트링"""\nprint(1)\n'),
    "sh": ("#", "echo hi\n"),
    "java": ("//", "class Main {}\n"),
    "cpp": ("//", "int main() { return 0; }\n"),
    "ts": ("//", "export const x = 1;\n"),
}


class KeepHeaderTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def put(self, name, text):
        p = self.dir / name
        p.write_bytes(text.encode("utf-8"))
        return p

    def test_keeps_header_for_every_language(self):
        for ext, (prefix, new) in CASES.items():
            with self.subTest(ext=ext):
                head = header_lines(prefix)
                p = self.put(f"f.{ext}", head + "옛 본문\n")
                self.assertEqual(self.mod.keep_header(p, new), head + new)

    def test_header_without_header_is_unchanged(self):
        p = self.put("f.py", "print('old')\n")
        self.assertEqual(self.mod.keep_header(p, "print('new')\n"), "print('new')\n")

    def test_missing_file_is_unchanged(self):
        self.assertEqual(self.mod.keep_header(self.dir / "none.py", "x\n"), "x\n")

    def test_new_text_already_has_header_is_not_duplicated(self):
        head = header_lines("#")
        p = self.put("f.py", header_lines("#").replace("sample", "old") + "old\n")
        new = head + "print(1)\n"
        self.assertEqual(self.mod.keep_header(p, new), new)

    def test_shebang_and_coding_lines_come_first(self):
        head = header_lines("#")
        lead = "#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n"
        p = self.put("f.py", lead + head + "old\n")
        self.assertEqual(self.mod.keep_header(p, lead + "print(1)\n"), lead + head + "print(1)\n")

    def test_design_memo_line_is_kept(self):
        for ext, (prefix, new) in CASES.items():
            with self.subTest(ext=ext):
                memo = f"{prefix} [설계 메모] 식별자(@file): X\n" if prefix else "<!-- [설계 메모] 식별자(@file): X -->\n"
                head = header_lines(prefix) + memo
                p = self.put(f"m.{ext}", head + "\n옛 본문\n")
                self.assertEqual(self.mod.keep_header(p, new), head + new)

    def test_idempotent(self):
        for ext, (prefix, new) in CASES.items():
            with self.subTest(ext=ext):
                p = self.put(f"i.{ext}", header_lines(prefix) + "옛 본문\n")
                once = self.mod.keep_header(p, new)
                self.assertEqual(self.mod.keep_header(p, once), once)
                # 파일에 써 놓고 다시 적용해도 같다
                p.write_bytes(once.encode("utf-8"))
                self.assertEqual(self.mod.keep_header(p, new), once)

    def test_header_bytes_are_preserved_exactly(self):
        # 날짜·공백·CRLF 를 포함해 한 글자도 바꾸지 않는다
        head = header_lines("//").replace("2026-11-06", "2020-01-02").replace("sample", "s  p\t")
        crlf = head.replace("\n", "\r\n")
        p = self.put("c.java", crlf + "old\r\n")
        out = self.mod.keep_header(p, "class A {}\n")
        self.assertEqual(out.encode("utf-8"), crlf.encode("utf-8") + b"class A {}\n")

    def test_jekyll_frontmatter_is_not_a_source_header(self):
        # 헤더가 없는(Jekyll 프론트매터만 있는) md 는 헤더로 보지 않는다
        p = self.put("post.md", "---\nlayout: post\ntitle: x\n---\nbody\n")
        self.assertEqual(self.mod.keep_header(p, "NEW\n"), "NEW\n")

    def test_unknown_extension_is_unchanged(self):
        p = self.put("f.json", header_lines("//") + "{}\n")
        self.assertEqual(self.mod.keep_header(p, "{}\n"), "{}\n")

    def test_unclosed_header_is_unchanged(self):
        p = self.put("f.py", "# ---\n# title: x\n# license: MIT\nprint(1)\n")
        self.assertEqual(self.mod.keep_header(p, "NEW\n"), "NEW\n")


def load_script(name, pre_modules=None):
    """scripts/<name>.py 를 불러온다. 이 저장소엔 contents_data 가 없어 pre_modules 로 가짜 모듈을 먼저 넣는다."""
    import sys
    import types

    sys.path.insert(0, str(HERE))
    added = []
    for mod_name, attrs in (pre_modules or {}).items():
        m = types.ModuleType(mod_name)
        m.__dict__.update(attrs)
        sys.modules[mod_name] = m
        added.append(mod_name)
    try:
        spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.path.remove(str(HERE))
        for mod_name in added:
            sys.modules.pop(mod_name, None)
    return mod


class WritePointsTest(unittest.TestCase):
    """생성 스크립트의 실제 쓰기 경로가 헤더를 지우지 않는지 (임시 디렉터리에서만 쓴다)."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def put(self, rel, text):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))
        return p

    def test_generate_missing_content_katas_write_kata(self):
        pre = {
            "scripts.contents_data": {},
            "scripts.contents_data.katas_expansion": {"ALL_EXPANSION_KATAS": []},
            "scripts.contents_data.katas_expansion.content03_expansion": {"BOOK03_KATAS": []},
            "scripts.contents_data.katas_expansion.batch2_expansion": {"BATCH2_KATAS": []},
            "scripts.contents_data.katas_expansion.batch3_expansion": {"BATCH3_KATAS": []},
        }
        mod = load_script("generate_missing_content_katas", pre)
        mod.TRACKS_DIR = str(self.dir / "tracks")
        base = "tracks/b/c/k"
        jh, ph = header_lines("//"), header_lines("#")
        self.put(f"{base}/Main.java", jh + "old\n")
        self.put(f"{base}/Test.java", jh + "old\n")
        self.put(f"{base}/main.py", "old\n")  # main.* 은 헤더가 없다
        self.put(f"{base}/test.py", ph + "old\n")
        for lang, main_f, test_f, hdr in (("java", "Main.java", "Test.java", jh), ("py", "main.py", "test.py", ph)):
            for _ in range(2):  # 두 번째 실행도 같다
                mod.write_kata("b", "c", "k", "T", "C", "  MAIN  ", "  TEST  ", lang)
            kd = self.dir / "tracks/b/c/k"
            if lang == "java":
                self.assertEqual((kd / main_f).read_text(encoding="utf-8"), hdr + "MAIN\n")
                self.assertEqual((kd / test_f).read_text(encoding="utf-8"), hdr + "TEST\n")
            else:
                self.assertEqual((kd / main_f).read_text(encoding="utf-8"), "MAIN\n")
                self.assertEqual((kd / test_f).read_text(encoding="utf-8"), hdr + "TEST\n")

    def test_generate_all_contents_generate_all(self):
        mod = load_script("generate_all_contents")
        items = [
            {"track_dir": "t", "chapter_dir": "c", "chapter_num": 1, "section_slug": f"s_{lang}", "lang": lang,
             "book_title": "B", "chapter_title": "C", "title": "T", "concept": "x",
             "target_code": "TARGET\n", "test_code": "TEST\n"}
            for lang in ("py", "java")
        ]
        mod.load_all_items = lambda: items
        mod.TRACKS_DIR = str(self.dir / "tracks")
        ph, jh = header_lines("#"), header_lines("//")
        mdh = header_lines("")
        self.put("tracks/t/c/s_py/test_main.py", ph + "old\n")
        self.put("tracks/t/c/s_py/main.py", "old\n")
        self.put("tracks/t/c/s_java/Main.java", jh + "old\n")
        self.put("tracks/t/c/s_java/Test.java", jh + "old\n")
        self.put("tracks/README.md", mdh + "old\n")
        snap = []
        for _ in range(2):
            mod.generate_all(force=True)
            snap.append({p.relative_to(self.dir): p.read_bytes() for p in (self.dir / "tracks").rglob("*") if p.is_file()})
        self.assertEqual(snap[0], snap[1])  # 두 번째 실행 변경 0
        t = self.dir / "tracks"
        self.assertEqual((t / "t/c/s_py/test_main.py").read_text(encoding="utf-8"), ph + "TEST\n")
        self.assertEqual((t / "t/c/s_py/main.py").read_text(encoding="utf-8"), "TARGET\n")
        self.assertEqual((t / "t/c/s_java/Main.java").read_text(encoding="utf-8"), jh + "TARGET\n")
        self.assertEqual((t / "t/c/s_java/Test.java").read_text(encoding="utf-8"), jh + "TEST\n")
        self.assertTrue((t / "README.md").read_text(encoding="utf-8").startswith("# "))  # README 는 제외 대상이라 헤더를 보존하지 않는다
        self.assertFalse((t / "t/c/s_py/README.md").read_text(encoding="utf-8").startswith("---"))

    def test_snippets_export_markdown_and_posts(self):
        import datetime

        mod = load_script("snippets")
        reg = {"updated_at": "2026-01-01", "snippets": [
            {"id": "s1", "title": "S1", "language": "py", "book": "b", "path": "p", "code": "x = 1",
             "test_code": "assert 1", "status": "PENDING_REVIEW"}]}
        mod.load_registry = lambda: reg
        mod.locate = None
        mod.TIPS_DIR = self.dir / "tips"
        mod.POSTS_DIR = self.dir / "tips" / "posts"
        mod.SNIPPETS_MD_FILE = self.dir / "tips" / "snippets.md"
        mdh = header_lines("")
        today = datetime.date.today().isoformat()
        self.put("tips/snippets.md", mdh + "old\n")
        self.put(f"tips/posts/{today}-s1.md", mdh + "old\n")
        snap = []
        for _ in range(2):
            mod.export_markdown()
            mod.export_blog_posts()
            snap.append({p.name: p.read_bytes() for p in (self.dir / "tips").rglob("*.md")})
        self.assertEqual(snap[0], snap[1])
        self.assertTrue((self.dir / "tips/snippets.md").read_text(encoding="utf-8").startswith(mdh + "# "))
        post = (self.dir / f"tips/posts/{today}-s1.md").read_text(encoding="utf-8")
        self.assertTrue(post.startswith(mdh + "---\nlayout: post\n"))


if __name__ == "__main__":
    unittest.main()
