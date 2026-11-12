// ---
// title: practice/09_junit_in_action/03_junit_architecture/01_three_tier_architecture/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (!"junit-jupiter-engine".equals(Main.getEngineName(true))) throw new AssertionError();
        System.out.println("PASS: 3.1 Test");
    }
}
