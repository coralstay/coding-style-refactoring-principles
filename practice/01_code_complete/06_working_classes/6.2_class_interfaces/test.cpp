// ---
// title: practice/01_code_complete/06_working_classes/6.2_class_interfaces/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { ReadOnlyCounter c; c.increment(); assert(c.value() == 1); return 0; }
