// ---
// title: practice/07_unit_testing/11_unit_testing_anti_patterns/01_anti_pattern_private_methods/test.ts
// description: "《단위 테스트: 생산성과 품질을 위한 단위 테스트 원칙과 패턴》(Vladimir Khorikov 저, 에이콘)"
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { SafeCalculator } from "./main";
import assert from "assert";
assert.strictEqual(new SafeCalculator().calculate(10), 20);
console.log("PASS: 11.1 Test");
