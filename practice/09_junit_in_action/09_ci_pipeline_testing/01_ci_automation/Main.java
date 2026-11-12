// ---
// title: practice/09_junit_in_action/09_ci_pipeline_testing/01_ci_automation/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static boolean evaluatePipeline(boolean testsPass, boolean lintPass) {
        return testsPass && lintPass;
    }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action 9.1] CI 통과 여부: " + evaluatePipeline(true, true));
    }
}
