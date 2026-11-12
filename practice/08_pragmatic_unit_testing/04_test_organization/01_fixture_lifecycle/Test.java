// ---
// title: practice/08_pragmatic_unit_testing/04_test_organization/01_fixture_lifecycle/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.Account acc = new Main.Account();
        acc.deposit(20);
        if (acc.getBalance() != 120) throw new AssertionError();
        System.out.println("PASS: 4.1 Test");
    }
}
