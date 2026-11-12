// ---
// title: practice/06_tdd/28_green_bar_patterns/01_triangulation_rule/Main.java
// description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

class MaxFinder {
    public static int max(int a, int b) {
        return (a > b) ? a : b;
    }

    public static void main(String[] args) {
        System.out.println("[Beck 28.1] Max: " + max(10, 20));
    }
}
