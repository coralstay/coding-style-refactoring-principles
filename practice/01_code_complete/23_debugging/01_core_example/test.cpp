// ---
// title: practice/01_code_complete/23_debugging/01_core_example/test.cpp
// description: 《Code Complete 2판》(Steve McConnell 저, 정보문화사)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

#include <cassert>
int main() {
    int data[] = {10, 20, 30};
    assert(binarySearch(data, 3, 20) == 1);
    return 0;
}
