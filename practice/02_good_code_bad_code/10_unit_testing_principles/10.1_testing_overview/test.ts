// ---
// title: practice/02_good_code_bad_code/10_unit_testing_principles/10.1_testing_overview/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { multiply } from "./main";
import assert from "assert";
assert.strictEqual(multiply(2, 5), 10);
console.log("PASS: 10.1 Test");
