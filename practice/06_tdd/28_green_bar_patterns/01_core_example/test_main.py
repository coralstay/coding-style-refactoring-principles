# ---
# title: practice/06_tdd/28_green_bar_patterns/01_core_example/test_main.py
# description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---

from main import add
assert add(2, 3) == 5
assert add(5, 5) == 10
print("PASS: TDD Ch 28")
