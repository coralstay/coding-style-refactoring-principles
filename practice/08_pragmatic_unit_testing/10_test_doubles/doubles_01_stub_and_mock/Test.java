// ---
// title: practice/08_pragmatic_unit_testing/10_test_doubles/doubles_01_stub_and_mock/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.PaymentService stub = amt -> amt > 0;
        Main.OrderManager mgr = new Main.OrderManager(stub);
        if (!mgr.processOrder(500)) throw new AssertionError();
        System.out.println("PASS: 10.1 Test");
    }
}
