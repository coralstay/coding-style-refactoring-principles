// ---
// title: practice/02_good_code_bad_code/09_reusable_code/01_core_example/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { ImmutableStack } from "./main";
import assert from "assert";

const s = new ImmutableStack<string>().push("A").push("B");
assert.strictEqual(s.peek(), "B");
assert.strictEqual(s.size(), 2);
console.log("PASS: Ch 09 Test");
