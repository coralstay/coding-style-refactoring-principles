// ---
// title: practice/05_legacy_code/09_cant_harness_class/01_pass_null_and_subclass/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { Service s(nullptr); assert(s.run()); return 0; }
