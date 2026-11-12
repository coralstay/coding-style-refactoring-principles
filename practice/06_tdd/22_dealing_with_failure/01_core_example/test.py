# ---
# title: practice/06_tdd/22_dealing_with_failure/01_core_example/test.py
# description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---

# Unit test: content=06_tdd | chapter=22_dealing_with_failure | section=01_core_example | pages=실습 과제
import pathlib

if __name__ == "__main__":
    main_file = pathlib.Path(__file__).with_name("main.py")
    assert main_file.is_file()
    print("PASS: 01_core_example")
