# ---
# title: practice/06_tdd/23_how_suite_it_is/01_core_example/test_main.py
# description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---

from main import TestSuite
s = TestSuite()
s.add(1)
s.add(2)
assert s.count() == 2
print("PASS: TDD Ch 23")
