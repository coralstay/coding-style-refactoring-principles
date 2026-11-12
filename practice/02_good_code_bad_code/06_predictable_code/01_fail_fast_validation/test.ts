// ---
// title: practice/02_good_code_bad_code/06_predictable_code/01_fail_fast_validation/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { calculateMonthlyPayment } from "./main";
import assert from "assert";

assert.strictEqual(calculateMonthlyPayment(1200, 12), 100);
assert.throws(() => calculateMonthlyPayment(-500, 10));
assert.throws(() => calculateMonthlyPayment(1000, 0));
console.log("PASS: 6.1 Fail-Fast Validation");
