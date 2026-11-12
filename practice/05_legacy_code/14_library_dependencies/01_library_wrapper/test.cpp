// ---
// title: practice/05_legacy_code/14_library_dependencies/01_library_wrapper/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
#include <string>
int main() { ThirdPartyWrapper w; assert(w.query() == "LIB_DATA"); return 0; }
