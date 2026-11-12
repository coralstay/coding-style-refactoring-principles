// ---
// title: practice/01_code_complete/10_general_issues_variables/01_variable_initialization/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
#include <iostream>

int calculateTotalScore(int baseScore, int bonus);

int main() {
    assert(calculateTotalScore(100, 20) == 120);
    assert(calculateTotalScore(0, 0) == 0);
    std::cout << "PASS: 10.1 Variable Initialization" << std::endl;
    return 0;
}
