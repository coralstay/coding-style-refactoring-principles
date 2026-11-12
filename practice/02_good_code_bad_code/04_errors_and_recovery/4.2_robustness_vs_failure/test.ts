// ---
// title: practice/02_good_code_bad_code/04_errors_and_recovery/4.2_robustness_vs_failure/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { parsePositiveInt } from "./main";
import assert from "assert";
assert.strictEqual(parsePositiveInt("100"), 100);
assert.throws(() => parsePositiveInt("-5"), /Fail-Fast/);
assert.throws(() => parsePositiveInt("abc"), /Fail-Fast/);
console.log("PASS: 4.2 Test");
