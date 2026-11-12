// ---
// title: practice/05_legacy_code/08_how_to_add_feature/01_tdd_in_legacy/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { TaxCalculator tc; assert(tc.calculate(200.0, 0.1) == 20.0); return 0; }
