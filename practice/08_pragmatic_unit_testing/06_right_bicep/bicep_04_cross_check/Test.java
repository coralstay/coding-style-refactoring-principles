// ---
// title: practice/08_pragmatic_unit_testing/06_right_bicep/bicep_04_cross_check/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (Main.sumIterative(20) != Main.sumFormula(20)) throw new AssertionError();
        System.out.println("PASS: Cross-check Test");
    }
}
