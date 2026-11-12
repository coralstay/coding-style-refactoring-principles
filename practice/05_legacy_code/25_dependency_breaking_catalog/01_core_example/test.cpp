// ---
// title: practice/05_legacy_code/25_dependency_breaking_catalog/01_core_example/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
class FakeTime : public TimeProvider {
public:
    long long getNow() override { return 9999; }
};
int main() {
    FakeTime ft;
    assert(ft.getNow() == 9999);
    return 0;
}
