# ---
# title: practice/06_tdd/30_design_patterns/04_pluggable_object/test.py
# description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
# authors: [coralstay]
# license: AGPL-3.0-only
# status: draft
# created_date: '2026-11-12'
# updated_date: '2026-11-12'
# ---

from main import OrderCheckout, NormalDiscount, VipDiscount

regular = OrderCheckout(NormalDiscount())
assert regular.checkout(100.0) == 100.0

vip = OrderCheckout(VipDiscount())
assert vip.checkout(100.0) == 80.0

print("PASS: 30.5 Pluggable Object")
