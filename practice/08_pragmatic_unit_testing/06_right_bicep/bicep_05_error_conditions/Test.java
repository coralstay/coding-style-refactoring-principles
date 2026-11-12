// ---
// title: practice/08_pragmatic_unit_testing/06_right_bicep/bicep_05_error_conditions/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        try {
            Main.parseToken("INVALID");
            throw new AssertionError();
        } catch (RuntimeException e) {
            System.out.println("PASS: Error Test");
        }
    }
}
