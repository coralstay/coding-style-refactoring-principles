// ---
// title: practice/08_pragmatic_unit_testing/10_test_doubles/01_core_example/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.Database stubDb = () -> 5;
        Main.Service svc = new Main.Service(stubDb);
        if (!svc.hasData()) throw new AssertionError();
        System.out.println("PASS: Pragmatic Ch 10");
    }
}
