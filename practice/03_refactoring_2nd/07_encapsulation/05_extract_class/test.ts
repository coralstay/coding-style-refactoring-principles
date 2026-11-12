// ---
// title: practice/03_refactoring_2nd/07_encapsulation/05_extract_class/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { Person, TelephoneNumber } from "./main";
import assert from "assert";
const p = new Person("Fowler", "031", "999-8888");
assert.strictEqual(p.telephone.toString(), "(031) 999-8888");
console.log("PASS: 7.5 Extract Class");
