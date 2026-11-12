// ---
// title: practice/03_refactoring_2nd/09_organizing_data/01_core_example/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { potentialEnergy, GRAVITATIONAL_CONSTANT } from "./main";
import assert from "assert";
assert.strictEqual(potentialEnergy(1, 1), GRAVITATIONAL_CONSTANT);
console.log("PASS: Ch 09 Test");
