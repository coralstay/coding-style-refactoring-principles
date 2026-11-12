// ---
// title: practice/05_legacy_code/25_dependency_breaking/22_template_redefinition/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>

class MockSocketPolicy {
public:
    std::string read() { return "MockPacket"; }
};

int main() {
    NetworkReader<MockSocketPolicy> testReader;
    assert(testReader.readMessage() == "Msg: MockPacket");
    return 0;
}
