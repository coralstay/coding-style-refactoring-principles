// ---
// title: practice/09_junit_in_action/16_testing_spring_applications/01_spring_context_test/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.BeanContainer bc = new Main.BeanContainer();
        if (!"Hello from Spring Bean".equals(bc.getGreeting())) throw new AssertionError();
        System.out.println("PASS: 16.1 Test");
    }
}
