// ---
// title: practice/03_refactoring_2nd/03_bad_smells/smell_07_divergent_change/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { FinancialReport, ReportPdfRenderer } from "./main";
import assert from "assert";
assert.ok(new ReportPdfRenderer().render(new FinancialReport(100)).includes("100"));
console.log("PASS: Smell 07 Test");
