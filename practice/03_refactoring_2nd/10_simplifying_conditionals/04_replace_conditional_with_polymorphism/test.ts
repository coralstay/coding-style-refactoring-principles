// ---
// title: practice/03_refactoring_2nd/10_simplifying_conditionals/04_replace_conditional_with_polymorphism/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { createBird } from "./main";
import assert from "assert";
assert.strictEqual(createBird("european").getSpeed(), 35);
assert.strictEqual(createBird("african").getSpeed(), 40);
console.log("PASS: 10.4 Replace Conditional with Polymorphism");
