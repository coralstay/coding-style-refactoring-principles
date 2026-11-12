// ---
// title: practice/09_junit_in_action/02_exploring_core_junit/01_core_annotations/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static boolean isEven(int n) { return n % 2 == 0; }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action 2.1] isEven(4): " + isEven(4));
    }
}
