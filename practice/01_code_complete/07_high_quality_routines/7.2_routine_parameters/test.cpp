// ---
// title: practice/01_code_complete/07_high_quality_routines/7.2_routine_parameters/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { assert(clampRange(50, 0, 100) == 50); assert(clampRange(-5, 0, 100) == 0); return 0; }
