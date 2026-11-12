#!/usr/bin/env python3
# ---
# title: test_apply_file_frontmatter
# description: apply_file_frontmatter.py가 헤더 변환·옛 배너 제거·멱등·제외 대상을 지키는지 확인하는 unittest
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---
"""apply_file_frontmatter.py 의 자체 점검 (표준 라이브러리 unittest만 쓴다).

실행: python3 scripts/test_apply_file_frontmatter.py

점검 대상 동작(TASK-34 A파트):
  - 옛 @file/@path/@book 배너 대신 source-header 헤더를 내보낸다 (@path -> title, @book -> description)
  - cpp / ts / java / py / sh / md 모두 알맞은 주석 접두사로 쓴다
  - 옛 배너를 제거한다 (본문은 그대로)
  - 두 번 돌려도 결과가 같다 (멱등) — 날짜가 바뀐 뒤에 돌려도 created/updated 는 그대로다
  - 제외 대상(practice/**/main.*, README.md)은 건드리지 않는다
  - 내보낸 헤더를 source-header lint --strict 가 통과시킨다 (도구가 있을 때만)
"""

import hashlib
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_HEADER = Path.home() / "githubs" / "dev-tools" / "source-header" / "source-header.py"


def load_generator():
    spec = importlib.util.spec_from_file_location("apply_file_frontmatter", HERE / "apply_file_frontmatter.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


BOOK = "《Code Complete 2판》(Steve McConnell 저, 정보문화사)"
D = "01_code_complete/01_welcome/01_core_example"
BAR = "=" * 78


def slash_banner(prefix, name, path):
    return (
        f"{prefix} {BAR}\n{prefix} @file: {name}\n{prefix} @path: {path}\n{prefix} @book: {BOOK}\n{prefix} {BAR}\n\n"
    )


def md_banner(name, path):
    return f"<!--\n{BAR}\n@file: {name}\n@path: {path}\n@book: {BOOK}\n{BAR}\n-->\n\n"


CPP_BODY = '#include <cassert>\nint main() { assert(1); return 0; }\n'
TS_BODY = 'import { x } from "./main";\nconsole.log(x);\n'
JAVA_BODY = "public class Main {\n    public static void main(String[] a) {}\n}\n"
PY_BODY = "from main import f\nassert f() == 1\n"
MD_BODY = "# 제목\n\n본문\n"


class GeneratorTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_generator()
        self.tmp = Path(tempfile.mkdtemp(prefix="afm-test-")).resolve()
        self.practice = self.tmp / "practice"
        self.mod.REPO_ROOT = self.tmp
        self.mod.PRACTICE_DIR = self.practice
        self.mod.today_iso = lambda: "2026-11-12"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def make(self, rel, text):
        p = self.practice / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def old(self, rel, body):
        """옛 배너(@path 는 tracks/ 로 적혀 있던 실제 모습 그대로)를 붙인 파일을 만든다."""
        name = rel.rsplit("/", 1)[1]
        path = f"tracks/{rel}"
        if name.endswith(".md"):
            return self.make(rel, md_banner(name, path) + body)
        prefix = "#" if name.endswith((".py", ".sh")) else "//"
        return self.make(rel, slash_banner(prefix, name, path) + body)

    def run_tree(self):
        n = 0
        for p in sorted(self.practice.rglob("*")):
            if p.is_file() and self.mod.process_file(p):
                n += 1
        return n

    def test_34_a_cpp_emits_header_not_banner(self):
        p = self.old(f"{D}/test.cpp", CPP_BODY)
        self.assertTrue(self.mod.process_file(p))
        out = p.read_text(encoding="utf-8")
        self.assertTrue(out.startswith("// ---\n"), out[:80])
        self.assertIn(f"// title: practice/{D}/test.cpp\n", out)
        self.assertIn(f"// description: {BOOK}\n", out)
        self.assertIn("// authors: [coralstay]\n", out)
        self.assertIn("// license: AGPL-3.0-only\n", out)
        self.assertIn("// status: draft\n", out)
        self.assertIn("// created_date: '2026-11-12'\n", out)
        self.assertIn("// updated_date: '2026-11-12'\n", out)
        self.assertNotIn("@path", out)
        self.assertNotIn("@book", out)
        self.assertNotIn("@file", out)  # @file 은 파일 이름과 같으므로 title 에 이미 있다
        self.assertNotIn("====", out)
        self.assertTrue(out.endswith("// ---\n\n" + CPP_BODY))

    def test_34_a_ts_and_java_use_slash_prefix(self):
        for name, body in [("test.ts", TS_BODY), ("Main.java", JAVA_BODY)]:
            p = self.old(f"{D}/{name}", body)
            self.assertTrue(self.mod.process_file(p))
            out = p.read_text(encoding="utf-8")
            self.assertTrue(out.startswith("// ---\n"), name)
            self.assertIn(f"// title: practice/{D}/{name}\n", out)
            self.assertNotIn("@path", out)
            self.assertTrue(out.endswith("// ---\n\n" + body), name)

    def test_34_a_py_keeps_shebang_first(self):
        p = self.make(f"{D}/test_main.py", "#!/usr/bin/env python3\n" + slash_banner("#", "test_main.py", f"tracks/{D}/test_main.py") + PY_BODY)
        self.mod.process_file(p)
        out = p.read_text(encoding="utf-8")
        self.assertTrue(out.startswith("#!/usr/bin/env python3\n# ---\n"), out[:80])
        self.assertNotIn("@book", out)
        self.assertTrue(out.endswith("# ---\n\n" + PY_BODY))

    def test_34_a_sh_without_banner_gets_header(self):
        p = self.make(f"{D}/run.sh", "#!/bin/bash\necho hi\n")
        self.assertTrue(self.mod.process_file(p))
        out = p.read_text(encoding="utf-8")
        self.assertTrue(out.startswith("#!/bin/bash\n# ---\n# title: practice/"), out[:80])
        self.assertTrue(out.endswith("# ---\n\necho hi\n"))

    def test_34_a_md_header_is_first_block(self):
        p = self.old(f"{D}/PITFALLS.md", MD_BODY)
        self.mod.process_file(p)
        out = p.read_text(encoding="utf-8")
        self.assertTrue(out.startswith(f"---\ntitle: practice/{D}/PITFALLS.md\n"), out[:80])
        self.assertNotIn("<!--", out)
        self.assertNotIn("@path", out)
        self.assertTrue(out.endswith("---\n\n" + MD_BODY))

    def test_34_a_files_without_banner_get_header(self):
        """손으로 쓰거나 생성기가 한 번도 안 건드린 파일(배너 없음)에도 헤더를 단다."""
        for name, body in [("PITFALLS.md", MD_BODY), ("test.py", "# Unit test\nprint(1)\n")]:
            p = self.make(f"{D}/{name}", body)
            self.assertTrue(self.mod.process_file(p), name)
            out = p.read_text(encoding="utf-8")
            self.assertIn(f"title: practice/{D}/{name}\n", out)
            self.assertTrue(out.endswith("\n\n" + body), name)

    def test_34_a_file_id_differing_from_name_is_kept_as_memo(self):
        p = self.make(f"{D}/test.cpp", slash_banner("//", "good_code.cpp", f"tracks/{D}/test.cpp") + CPP_BODY)
        self.mod.process_file(p)
        out = p.read_text(encoding="utf-8")
        self.assertIn("// [설계 메모] 식별자(@file): good_code.cpp\n", out)
        before = out
        self.assertFalse(self.mod.process_file(p))
        self.assertEqual(before, p.read_text(encoding="utf-8"))
        self.assertTrue(out.endswith("\n\n" + CPP_BODY))

    def test_34_a_excluded_files_untouched(self):
        main = self.old(f"{D}/main.cpp", CPP_BODY)
        readme = self.make(f"{D}/README.md", "# r\n")
        skel = self.make(f"{D}/.skeleton/x.cpp", CPP_BODY)
        before = {p: p.read_bytes() for p in (main, readme, skel)}
        self.assertEqual(self.run_tree(), 0)
        for p, b in before.items():
            self.assertEqual(b, p.read_bytes(), p.name)
        # Main.java 처럼 대소문자가 다르면 제외 대상이 아니다(.source-header.json 의 glob 은 대소문자를 가린다)
        j = self.old(f"{D}/Main.java", JAVA_BODY)
        self.assertTrue(self.mod.process_file(j))

    def populate(self):
        self.old(f"{D}/test.cpp", CPP_BODY)
        self.old(f"{D}/test.ts", TS_BODY)
        self.old(f"{D}/Main.java", JAVA_BODY)
        self.old(f"{D}/test_main.py", PY_BODY)
        self.old(f"{D}/PITFALLS.md", MD_BODY)
        self.make(f"{D}/run.sh", "#!/bin/bash\necho hi\n")
        self.make(f"{D}/extra.md", MD_BODY)

    def snapshot(self):
        return {str(p): hashlib.md5(p.read_bytes()).hexdigest() for p in sorted(self.practice.rglob("*")) if p.is_file()}

    def test_34_a_idempotent(self):
        self.populate()
        self.assertEqual(self.run_tree(), 7)
        first = self.snapshot()
        self.assertEqual(self.run_tree(), 0)
        self.assertEqual(first, self.snapshot())

    def test_34_a_rerun_on_later_day_keeps_dates(self):
        self.populate()
        self.run_tree()
        first = self.snapshot()
        self.mod.today_iso = lambda: "2027-01-01"
        self.assertEqual(self.run_tree(), 0)
        self.assertEqual(first, self.snapshot())

    @unittest.skipUnless(SOURCE_HEADER.exists(), "source-header 도구가 없다")
    def test_34_a_output_passes_lint(self):
        self.populate()
        self.run_tree()
        # lint 는 git 이 추적하는 파일만 본다 — 임시 저장소를 만들어 add 해야 빈 통과가 되지 않는다
        subprocess.run(["git", "init", "-q"], cwd=self.tmp, check=True)
        subprocess.run(["git", "add", "-A"], cwd=self.tmp, check=True)
        r = subprocess.run(
            [sys.executable, str(SOURCE_HEADER), "lint", "--strict", str(self.practice)],
            capture_output=True, text=True, cwd=self.tmp,
        )
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
