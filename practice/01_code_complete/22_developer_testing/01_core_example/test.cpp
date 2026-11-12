// ---
// title: practice/01_code_complete/22_developer_testing/01_core_example/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() {
    assert(clamp(50, 0, 100) == 50);
    assert(clamp(-10, 0, 100) == 0);
    assert(clamp(150, 0, 100) == 100);
    return 0;
}
