// ---
// title: practice/02_good_code_bad_code/09_reusable_code/9.4_use_generics_properly/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { firstOrThrow } from "./main";
import assert from "assert";
assert.strictEqual(firstOrThrow([10, 20]), 10);
assert.throws(() => firstOrThrow([]), /비어 있습니다/);
console.log("PASS: 9.4 Test");
