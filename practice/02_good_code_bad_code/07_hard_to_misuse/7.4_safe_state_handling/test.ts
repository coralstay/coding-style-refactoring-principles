// ---
// title: practice/02_good_code_bad_code/07_hard_to_misuse/7.4_safe_state_handling/test.ts
// description: 《굿 코드, 배드 코드》(Tom Long 저, 위키북스)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import { shipOrder, OrderState } from "./main";
import assert from "assert";
const paid: OrderState = { status: "PAID", paidAt: new Date() };
const shipped = shipOrder(paid, "TRK_123");
assert.strictEqual(shipped.status, "SHIPPED");
assert.throws(() => shipOrder({ status: "DRAFT" }, "TRK"), /결제 완료된 주문만/);
console.log("PASS: 7.4 Test");
