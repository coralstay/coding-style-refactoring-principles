// ---
// title: practice/05_legacy_code/19_code_not_object_oriented/01_core_example/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int testStub(int x) { return 999; }
int main() {
    ActionFunc f = testStub;
    assert(f(1) == 999);
    return 0;
}
