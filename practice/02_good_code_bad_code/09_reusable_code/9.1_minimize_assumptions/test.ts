// ---
// title: practice/02_good_code_bad_code/09_reusable_code/9.1_minimize_assumptions/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { formatPath } from "./main";
import assert from "assert";
assert.strictEqual(formatPath("dir", "f"), "dir/f");
assert.strictEqual(formatPath("dir/", "f"), "dir/f");
console.log("PASS: 9.1 Test");
