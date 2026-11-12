// ---
// title: practice/09_junit_in_action/02_core_annotations/01_lifecycle_hooks/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import java.util.ArrayList;
import java.util.List;

class TestExecutionContext {
    public final List<String> logs = new ArrayList<>();

    public void before() { logs.add("BEFORE"); }
    public void after() { logs.add("AFTER"); }
    public void runTest(String testName) { logs.add("RUN:" + testName); }

    public static void main(String[] args) {
        System.out.println("[Tudose 2.1] Lifecycle Ready");
    }
}
