// ---
// title: practice/05_legacy_code/21_changing_same_code/01_open_class_consolidation/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
#include <string>
int main() { assert(SharedFormatter::formatCurrency(1000) == "$10"); return 0; }
