// ---
// title: practice/09_junit_in_action/06_parameterized_and_dynamic/02_value_source/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        String[] palindromes = {"radar", "level", "rotor", "kayak", "madam"};
        for (String word : palindromes) {
            if (!Main.isPalindrome(word)) {
                throw new AssertionError("Failed for palindrome: " + word);
            }
        }
        System.out.println("PASS: 6.2 @ValueSource Parameterized Test");
    }
}
