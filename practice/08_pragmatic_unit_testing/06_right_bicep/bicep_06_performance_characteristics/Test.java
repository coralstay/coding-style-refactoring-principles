// ---
// title: practice/08_pragmatic_unit_testing/06_right_bicep/bicep_06_performance_characteristics/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        long start = System.currentTimeMillis();
        Main.fastComputation();
        long elapsed = System.currentTimeMillis() - start;
        if (elapsed > 100) throw new AssertionError();
        System.out.println("PASS: Performance Test");
    }
}
