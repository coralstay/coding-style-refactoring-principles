// ---
// title: practice/02_good_code_bad_code/09_reusable_code/9.3_careful_defaults/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { validateConnection } from "./main";
import assert from "assert";
assert.strictEqual(validateConnection({ host: "localhost", port: 8080 }), true);
console.log("PASS: 9.3 Test");
