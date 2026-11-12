// ---
// title: practice/09_junit_in_action/01_junit_jumpstart/01_core_example/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static class Calculator {
        public int add(int x, int y) { return x + y; }
    }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action Ch 1] 계산기 시작: " + new Calculator().add(1, 1));
    }
}
