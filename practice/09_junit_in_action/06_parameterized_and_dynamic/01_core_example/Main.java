// ---
// title: practice/09_junit_in_action/06_parameterized_and_dynamic/01_core_example/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static boolean isPalindrome(String s) {
        return new StringBuilder(s).reverse().toString().equalsIgnoreCase(s);
    }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action Ch 6] 회문 검사: " + isPalindrome("radar"));
    }
}
