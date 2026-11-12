// ---
// title: practice/05_legacy_code/20_class_too_big/01_incubator_class/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { InvoiceIncubator inc; assert(inc.computeTax(500.0) == 50.0); return 0; }
