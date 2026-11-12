// ---
// title: practice/02_good_code_bad_code/05_readable_code/5.5_avoid_nested_code/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { validateUser } from "./main";
import assert from "assert";
assert.strictEqual(validateUser(null), false);
assert.strictEqual(validateUser({ active: false, age: 30 }), false);
assert.strictEqual(validateUser({ active: true, age: 20 }), true);
console.log("PASS: 5.5 Test");
