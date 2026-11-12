// ---
// title: practice/03_refactoring_2nd/03_bad_smells/smell_06_mutable_data/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { addItem } from "./main";
import assert from "assert";
const orig = [1];
const next = addItem(orig, 2);
assert.deepStrictEqual(orig, [1]);
assert.deepStrictEqual(next, [1, 2]);
console.log("PASS: Smell 06 Test");
