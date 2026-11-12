// ---
// title: practice/02_good_code_bad_code/07_hard_to_misuse/7.2_ensure_valid_state_at_creation/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { MoneyAmount } from "./main";
import assert from "assert";
assert.doesNotThrow(() => new MoneyAmount(50, "KRW"));
assert.throws(() => new MoneyAmount(-1, "USD"), /음수/);
assert.throws(() => new MoneyAmount(10, ""), /3자리/);
console.log("PASS: 7.2 Test");
