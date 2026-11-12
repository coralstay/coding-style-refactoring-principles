// ---
// title: practice/09_junit_in_action/22_test_pyramid_strategy/02_component_testing/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.InMemoryUserStore store = new Main.InMemoryUserStore();
        Main.UserServiceComponent comp = new Main.UserServiceComponent(store);

        String res = comp.registerUser("1001", "Joshua");
        if (!"SUCCESS:Joshua".equals(res)) throw new AssertionError("Component registration failed");
        if (!"Joshua".equals(store.find("1001"))) throw new AssertionError("Store verification failed");

        System.out.println("PASS: 22.2 Component Testing Layer");
    }
}
