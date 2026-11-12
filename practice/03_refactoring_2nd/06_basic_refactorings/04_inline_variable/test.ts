// ---
// title: practice/03_refactoring_2nd/06_basic_refactorings/04_inline_variable/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { isOverPrice } from "./main";
import assert from "assert";
assert.strictEqual(isOverPrice({ basePrice: 1500 }), true);
assert.strictEqual(isOverPrice({ basePrice: 500 }), false);
console.log("PASS: 6.4 Inline Variable");
