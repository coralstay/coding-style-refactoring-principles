// ---
// title: practice/01_code_complete/07_high_quality_routines/01_core_example/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
#include <cmath>
int main() {
    assert(std::abs(calculatePythagoreanDistance(3.0, 4.0) - 5.0) < 1e-9);
    return 0;
}
