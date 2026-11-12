// ---
// title: practice/09_junit_in_action/02_exploring_core_junit/03_nested_tests/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static class StackContext {
        public static boolean isStackEmpty(int size) { return size == 0; }
    }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action 2.3] 중첩 컨텍스트 테스트");
    }
}
