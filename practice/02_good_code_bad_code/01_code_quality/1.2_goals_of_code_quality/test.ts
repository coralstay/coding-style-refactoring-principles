// ---
// title: practice/02_good_code_bad_code/01_code_quality/1.2_goals_of_code_quality/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { QualityGoals } from "./main";
import assert from "assert";
assert.strictEqual(QualityGoals.evaluate(true, true, true, true), true);
assert.strictEqual(QualityGoals.evaluate(true, false, true, true), false);
console.log("PASS: 1.2 Test");
