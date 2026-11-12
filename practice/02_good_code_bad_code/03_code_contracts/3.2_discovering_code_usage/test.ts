// ---
// title: practice/02_good_code_bad_code/03_code_contracts/3.2_discovering_code_usage/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { computeTaxRate } from "./main";
import assert from "assert";
assert.strictEqual(computeTaxRate("KR"), 0.10);
assert.strictEqual(computeTaxRate("US"), 0.08);
console.log("PASS: 3.2 Test");
