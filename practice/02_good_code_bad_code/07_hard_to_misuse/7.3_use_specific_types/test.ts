// ---
// title: practice/02_good_code_bad_code/07_hard_to_misuse/7.3_use_specific_types/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { UserId } from "./main";
import assert from "assert";
assert.strictEqual(new UserId("USR_100").id, "USR_100");
assert.throws(() => new UserId("INVALID"), /접두어/);
console.log("PASS: 7.3 Test");
