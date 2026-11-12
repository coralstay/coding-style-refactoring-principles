// ---
// title: practice/02_good_code_bad_code/11_unit_testing_practices/01_core_example/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { DiscountCalculator } from "./main";
import assert from "assert";

// Arrange
const calc = new DiscountCalculator();

// Act
const finalPrice = calc.calculatePrice(10000, 20);

// Assert
assert.strictEqual(finalPrice, 8000);
console.log("PASS: Ch 11 Test");
