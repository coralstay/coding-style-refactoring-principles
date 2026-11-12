// ---
// title: practice/04_refactoring_to_patterns/06_simplification_refactorings/01_compose_method/Test.java
// description: 《패턴을 활용한 리팩터링》(Joshua Kerievsky 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (!new Main.TaskRunner().run().contains("Done")) throw new AssertionError();
        System.out.println("PASS: 6.1 Test");
    }
}
