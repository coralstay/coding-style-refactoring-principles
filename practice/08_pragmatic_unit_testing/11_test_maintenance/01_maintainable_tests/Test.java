// ---
// title: practice/08_pragmatic_unit_testing/11_test_maintenance/01_maintainable_tests/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (Main.sum(1, 2, 3, 4) != 10) throw new AssertionError();
        System.out.println("PASS: 11.1 Test");
    }
}
