// ---
// title: practice/09_junit_in_action/15_cloud_native_testing/01_container_testing/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (!Main.ContainerLifecycle.isHealthy(200)) throw new AssertionError();
        System.out.println("PASS: 15.1 Test");
    }
}
