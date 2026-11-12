// ---
// title: practice/05_legacy_code/25_dependency_breaking/14_introduce_static_setter/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>

class MockDatabaseConnection : public DatabaseConnection {
public:
    std::string query() override { return "FakeMockUserData"; }
};

int main() {
    MockDatabaseConnection mockDb;
    DatabaseConnection::setTestingInstance(&mockDb);
    UserService svc;
    assert(svc.getUserInfo() == "FakeMockUserData");
    return 0;
}
