// ---
// title: practice/03_refactoring_2nd/02_principles/01_two_hats/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { TwoHatsPolicy } from "./main";
import assert from "assert";
assert.strictEqual(TwoHatsPolicy.validateMode(true, false), true);
assert.strictEqual(TwoHatsPolicy.validateMode(true, true), false);
console.log("PASS: 2.1 Test");
