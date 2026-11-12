// ---
// title: practice/02_good_code_bad_code/05_readable_code/5.6_call_readability/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { searchWord } from "./main";
import assert from "assert";
assert.strictEqual(searchWord("Apple", "apple", { caseSensitive: false, matchWholeWord: false }), true);
assert.strictEqual(searchWord("Apple", "apple", { caseSensitive: true, matchWholeWord: false }), false);
console.log("PASS: 5.6 Test");
