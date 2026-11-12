// ---
// title: practice/06_tdd/02_degenerate_objects/01_core_example/Test.java
// description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.Dollar five = new Main.Dollar(5);
        if (five.times(2).amount != 10) throw new AssertionError();
        if (five.times(3).amount != 15) throw new AssertionError();
        System.out.println("PASS: TDD Ch 02");
    }
}
