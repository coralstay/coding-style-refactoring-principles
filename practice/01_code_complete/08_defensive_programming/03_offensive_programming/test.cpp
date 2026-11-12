// ---
// title: practice/01_code_complete/08_defensive_programming/03_offensive_programming/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
#include <stdexcept>

int main() {
    assert(OffensiveFlightController::calculateAltitude(200, 10) == 200);

    // 공격적 프로그래밍 검증: 잘못된 입력 시 즉시 fail-fast 예외 발생
    bool caught = false;
    try {
        OffensiveFlightController::calculateAltitude(-50, 10);
    } catch (const std::invalid_argument&) {
        caught = true;
    }
    assert(caught == true);
    std::cout << "PASS: 8.3 Offensive Programming\n";
    return 0;
}
