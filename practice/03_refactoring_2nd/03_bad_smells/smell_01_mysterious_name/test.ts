// ---
// title: practice/03_refactoring_2nd/03_bad_smells/smell_01_mysterious_name/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { calculateMonthlyNetIncome } from "./main";
import assert from "assert";
assert.strictEqual(calculateMonthlyNetIncome(5000, 2000), 3000);
console.log("PASS: Smell 01 Test");
