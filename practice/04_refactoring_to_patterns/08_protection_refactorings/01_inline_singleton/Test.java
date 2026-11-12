// ---
// title: practice/04_refactoring_to_patterns/08_protection_refactorings/01_inline_singleton/Test.java
// description: 《패턴을 활용한 리팩터링》(Joshua Kerievsky 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.HitCounter c1 = new Main.HitCounter();
        Main.HitCounter c2 = new Main.HitCounter();
        c1.increment();
        if (c1.getCount() != 1 || c2.getCount() != 0) throw new AssertionError();
        System.out.println("PASS: 8.1 Test");
    }
}
