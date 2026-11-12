// ---
// title: practice/02_good_code_bad_code/11_unit_testing_practices/11.5_mock_best_practices/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { PriceCalculator } from "./main";
import assert from "assert";
const calc = new PriceCalculator();
assert.strictEqual(calc.total([{ price: 10 }, { price: 30 }]), 40);
console.log("PASS: 11.5 Test");
