// ---
// title: practice/02_good_code_bad_code/02_layers_of_abstraction/2.1_null_and_pseudocode/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { safeFind } from "./main";
import assert from "assert";
assert.strictEqual(safeFind([1, 2, 3], x => x === 2), 2);
assert.strictEqual(safeFind([1, 2, 3], x => x === 99), null);
console.log("PASS: 2.1 Test");
