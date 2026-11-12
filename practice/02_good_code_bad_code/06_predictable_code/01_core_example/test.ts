// ---
// title: practice/02_good_code_bad_code/06_predictable_code/01_core_example/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { sortAscending } from "./main";
import assert from "assert";

const orig = [3, 1, 2];
const res = sortAscending(orig);
assert.deepStrictEqual(orig, [3, 1, 2]);
assert.deepStrictEqual(res, [1, 2, 3]);
console.log("PASS: Ch 06 Test");
