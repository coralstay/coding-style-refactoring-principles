// ---
// title: practice/01_code_complete/17_unusual_control_structures/01_recursion_base_case/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
#include <iostream>

long long factorialWithBaseCase(int n);

int main() {
    assert(factorialWithBaseCase(0) == 1);
    assert(factorialWithBaseCase(1) == 1);
    assert(factorialWithBaseCase(5) == 120);
    std::cout << "PASS: 17.1 Recursion Base Case" << std::endl;
    return 0;
}
