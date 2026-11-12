// ---
// title: practice/07_unit_testing/01_goal_of_unit_testing/01_core_example/test.ts
// description: "《단위 테스트: 생산성과 품질을 위한 단위 테스트 원칙과 패턴》(Vladimir Khorikov 저, 에이콘)"
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { ProjectHealth } from "./main";
import assert from "assert";
assert.strictEqual(ProjectHealth.isSustainable(80, true), true);
console.log("PASS: Ch 01 Test");
