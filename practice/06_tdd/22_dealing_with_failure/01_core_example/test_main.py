# ---
# title: practice/06_tdd/22_dealing_with_failure/01_core_example/test_main.py
# description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---

from main import TestResult
r = TestResult()
r.testStarted()
r.testFailed()
assert r.summary() == "1 run, 1 failed"
print("PASS: TDD Ch 22")
