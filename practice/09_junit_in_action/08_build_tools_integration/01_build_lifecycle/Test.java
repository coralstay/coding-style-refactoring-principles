// ---
// title: practice/09_junit_in_action/08_build_tools_integration/01_build_lifecycle/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (!"test".equals(Main.getPhase("test"))) throw new AssertionError();
        System.out.println("PASS: 8.1 Test");
    }
}
