// ---
// title: practice/09_junit_in_action/15_cloud_native_testing/01_container_testing/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static class ContainerLifecycle {
        public static boolean isHealthy(int status) { return status == 200; }
    }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action 15.1] 컨테이너 헬스체크: " + ContainerLifecycle.isHealthy(200));
    }
}
