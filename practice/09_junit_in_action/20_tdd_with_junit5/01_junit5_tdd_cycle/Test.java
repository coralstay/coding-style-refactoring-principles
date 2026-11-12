// ---
// title: practice/09_junit_in_action/20_tdd_with_junit5/01_junit5_tdd_cycle/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (Main.StringCalculator.add("") != 0) throw new AssertionError();
        if (Main.StringCalculator.add("5") != 5) throw new AssertionError();
        System.out.println("PASS: 20.1 Test");
    }
}
