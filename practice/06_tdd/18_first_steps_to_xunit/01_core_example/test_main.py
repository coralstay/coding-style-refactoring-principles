# ---
# title: practice/06_tdd/18_first_steps_to_xunit/01_core_example/test_main.py
# description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---

from main import WasRun

test = WasRun("testMethod")
assert test.wasRun is None
test.run()
assert test.wasRun == 1
print("PASS: TDD Ch 18")
