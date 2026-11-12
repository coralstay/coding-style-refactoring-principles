// ---
// title: practice/09_junit_in_action/06_parameterized_and_dynamic/01_core_example/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        String[] words = {"radar", "level", "noon"};
        for (String w : words) {
            if (!Main.isPalindrome(w)) throw new AssertionError();
        }
        System.out.println("PASS: JUnit in Action Ch 06");
    }
}
