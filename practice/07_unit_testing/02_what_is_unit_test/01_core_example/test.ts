// ---
// title: practice/07_unit_testing/02_what_is_unit_test/01_core_example/test.ts
// description: "《단위 테스트: 생산성과 품질을 위한 단위 테스트 원칙과 패턴》(Vladimir Khorikov 저, 에이콘)"
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { Warehouse } from "./main";
import assert from "assert";
const w = new Warehouse();
w.add("Apple", 10);
assert.strictEqual(w.has("Apple", 5), true);
assert.strictEqual(w.has("Apple", 15), false);
console.log("PASS: Ch 02 Test");
