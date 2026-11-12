// ---
// title: practice/05_legacy_code/10_cant_run_method/01_expose_protected_method/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { TestProcessor tp; assert(tp.testCompute(5) == 10); return 0; }
