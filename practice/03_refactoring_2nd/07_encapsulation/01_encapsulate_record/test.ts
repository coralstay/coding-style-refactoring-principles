// ---
// title: practice/03_refactoring_2nd/07_encapsulation/01_encapsulate_record/test.ts
// description: 《리팩터링 2판》(Martin Fowler 저, 한빛미디어)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { Organization } from "./main";
import assert from "assert";

const org = new Organization({ name: "Acme", country: "US" });
assert.strictEqual(org.name, "Acme");
org.name = "Acme Corp";
assert.strictEqual(org.name, "Acme Corp");
assert.strictEqual(org.country, "US");
console.log("PASS: 7.1 Encapsulate Record");
