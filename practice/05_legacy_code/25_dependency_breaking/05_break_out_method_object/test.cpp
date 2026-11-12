// ---
// title: practice/05_legacy_code/25_dependency_breaking/05_break_out_method_object/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>

int main() {
    OrderCalculator calc(1000, 10, 50);
    assert(calc.computeTax() == 100);
    assert(calc.computeNet() == 1050);
    return 0;
}
