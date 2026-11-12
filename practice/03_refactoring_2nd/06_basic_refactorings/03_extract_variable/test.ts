// ---
// title: practice/03_refactoring_2nd/06_basic_refactorings/03_extract_variable/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { calculateTotalPrice } from "./main";
import assert from "assert";
const total = calculateTotalPrice({ quantity: 100, itemPrice: 10 });
assert.strictEqual(total, 1100);
console.log("PASS: 6.3 Extract Variable");
