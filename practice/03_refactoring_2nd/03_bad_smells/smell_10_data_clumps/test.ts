// ---
// title: practice/03_refactoring_2nd/03_bad_smells/smell_10_data_clumps/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { GeoPoint } from "./main";
import assert from "assert";
const pt = new GeoPoint(10, 20);
assert.strictEqual(pt.lat, 10);
console.log("PASS: Smell 10 Test");
