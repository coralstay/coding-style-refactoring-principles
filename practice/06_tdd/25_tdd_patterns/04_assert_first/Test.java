// ---
// title: practice/06_tdd/25_tdd_patterns/04_assert_first/Test.java
// description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        // 단언 우선 작성: assert (expected == actual)
        int expected = 42;
        int actual = Main.multiply(6, 7);
        if (actual != expected) throw new AssertionError("Assert First failed");
        System.out.println("PASS: 25.5 Assert First");
    }
}
