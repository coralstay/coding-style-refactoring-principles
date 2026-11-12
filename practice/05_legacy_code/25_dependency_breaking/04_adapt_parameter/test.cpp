// ---
// title: practice/05_legacy_code/25_dependency_breaking/04_adapt_parameter/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
#include <string>

class FakeAdapter : public IParamAdapter {
public:
    std::string getData() override { return "MockedTestPayload"; }
};

int main() {
    FakeAdapter fake;
    BusinessService svc;
    assert(svc.process(&fake) == "Processed: MockedTestPayload");
    return 0;
}
