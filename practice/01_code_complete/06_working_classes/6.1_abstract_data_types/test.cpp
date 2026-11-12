// ---
// title: practice/01_code_complete/06_working_classes/6.1_abstract_data_types/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { BoundedQueue q(2); q.push(); assert(q.size() == 1); return 0; }
