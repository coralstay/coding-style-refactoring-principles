// ---
// title: practice/05_legacy_code/25_dependency_breaking/03_parameterize_constructor/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() { Dependency d; Consumer c(&d); assert(c.hasDependency()); return 0; }
