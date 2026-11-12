// ---
// title: practice/01_code_complete/28_managing_construction/28.1_configuration_management/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { assert(BRANCH_STRATEGY.find("Trunk") != std::string_view::npos); return 0; }
