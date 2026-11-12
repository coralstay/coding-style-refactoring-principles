// ---
// title: practice/05_legacy_code/25_dependency_breaking/01_subclass_and_override/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
class TestReader : public HardwareReader {
protected:
    int readRaw() override { return 50; }
};
int main() { TestReader tr; assert(tr.getValue() == 100); return 0; }
