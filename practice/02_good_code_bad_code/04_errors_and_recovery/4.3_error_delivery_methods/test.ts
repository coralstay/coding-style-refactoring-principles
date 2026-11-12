// ---
// title: practice/02_good_code_bad_code/04_errors_and_recovery/4.3_error_delivery_methods/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { findItem } from "./main";
import assert from "assert";
const ok = findItem(1);
assert.strictEqual(ok.ok, true);
const err = findItem(99);
assert.strictEqual(err.ok, false);
console.log("PASS: 4.3 Test");
