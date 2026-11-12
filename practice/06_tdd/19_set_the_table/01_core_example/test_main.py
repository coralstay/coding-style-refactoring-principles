# ---
# title: practice/06_tdd/19_set_the_table/01_core_example/test_main.py
# description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---

from main import WasRun

test = WasRun("testMethod")
test.run()
assert test.wasSetUp == 1
assert test.wasRun == 1
print("PASS: TDD Ch 19")
