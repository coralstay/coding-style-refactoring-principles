// ---
// title: practice/01_code_complete/17_unusual_control_structures/17.1_guard_clause_early_return/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { assert(processScore(80) == 80); assert(processScore(-10) == 0); return 0; }
