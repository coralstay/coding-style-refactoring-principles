// ---
// title: practice/04_refactoring_to_patterns/02_pattern_directed/01_overengineering/Test.java
// description: 《패턴을 활용한 리팩터링》(Joshua Kerievsky 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (new Main.SimpleCalculator().add(1, 1) != 2) throw new AssertionError();
        System.out.println("PASS: 2.1 Test");
    }
}
