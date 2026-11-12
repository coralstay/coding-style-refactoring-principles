// ---
// title: practice/07_unit_testing/07_refactoring_for_valuable_tests/01_core_example/test.ts
// description: "《단위 테스트: 생산성과 품질을 위한 단위 테스트 원칙과 패턴》(Vladimir Khorikov 저, 에이콘)"
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { UserDomain } from "./main";
import assert from "assert";
assert.strictEqual(UserDomain.canChangeEmail(false), true);
assert.strictEqual(UserDomain.canChangeEmail(true), false);
console.log("PASS: Ch 07 Test");
