// ---
// title: practice/01_code_complete/08_defensive_programming/8.1_assertions_and_contracts/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { assert(divideStrict(20, 4) == 5); return 0; }
