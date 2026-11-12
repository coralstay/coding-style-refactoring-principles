// ---
// title: practice/08_pragmatic_unit_testing/03_assertions/01_core_example/Test.java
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
            Main.divide(1.0, 0.0);
            throw new AssertionError("Should fail");
        } catch (IllegalArgumentException e) {
            System.out.println("PASS: Pragmatic Ch 03");
        }
    }
}
