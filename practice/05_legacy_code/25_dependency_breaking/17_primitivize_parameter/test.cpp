// ---
// title: practice/05_legacy_code/25_dependency_breaking/17_primitivize_parameter/test.cpp
// description: 《레거시 코드 활용 전략》(Michael Feathers 저, 에이콘)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>

int main() {
    assert(RequestParser::extractAuthToken("Bearer abc-123") == "abc-123");
    assert(RequestParser::extractAuthToken("Basic xyz") == "");
    assert(RequestParser::extractAuthToken("") == "");
    return 0;
}
