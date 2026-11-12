// ---
// title: practice/09_junit_in_action/16_testing_spring_applications/01_spring_context_test/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static class BeanContainer {
        public String getGreeting() { return "Hello from Spring Bean"; }
    }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action 16.1] " + new BeanContainer().getGreeting());
    }
}
