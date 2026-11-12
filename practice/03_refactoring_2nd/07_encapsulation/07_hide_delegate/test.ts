// ---
// title: practice/03_refactoring_2nd/07_encapsulation/07_hide_delegate/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { Person, Department } from "./main";
import assert from "assert";
const p = new Person(new Department("Martin Fowler"));
assert.strictEqual(p.manager, "Martin Fowler");
console.log("PASS: 7.7 Hide Delegate");
