// ---
// title: practice/02_good_code_bad_code/10_unit_testing_principles/01_core_example/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { SessionManager, Clock } from "./main";
import assert from "assert";

class FakeClock implements Clock {
    public now = 100000;
    getCurrentTimeMs(): number { return this.now; }
}

const fake = new FakeClock();
const mgr = new SessionManager(fake, 5000);
assert.strictEqual(mgr.isExpired(96000), false);
fake.now = 106000;
assert.strictEqual(mgr.isExpired(100000), true);
console.log("PASS: Ch 10 Test");
