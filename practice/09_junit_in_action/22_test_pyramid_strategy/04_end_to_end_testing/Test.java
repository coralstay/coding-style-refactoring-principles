// ---
// title: practice/09_junit_in_action/22_test_pyramid_strategy/04_end_to_end_testing/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        String res = Main.E2EFlowSimulator.runUserJourney("Bob", 500);
        if (!res.startsWith("SUCCESS")) throw new AssertionError("E2E journey failed");
        if (!"REJECTED".equals(Main.E2EFlowSimulator.runUserJourney("Bob", -10))) throw new AssertionError();
        System.out.println("PASS: 22.4 End-to-End Testing Layer");
    }
}
