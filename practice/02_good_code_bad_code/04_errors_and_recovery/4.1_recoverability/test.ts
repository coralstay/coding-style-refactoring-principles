// ---
// title: practice/02_good_code_bad_code/04_errors_and_recovery/4.1_recoverability/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { isRecoverable, NetworkError, OutOfMemoryFatalError } from "./main";
import assert from "assert";
assert.strictEqual(isRecoverable(new NetworkError("net")), true);
assert.strictEqual(isRecoverable(new OutOfMemoryFatalError("oom")), false);
console.log("PASS: 4.1 Test");
