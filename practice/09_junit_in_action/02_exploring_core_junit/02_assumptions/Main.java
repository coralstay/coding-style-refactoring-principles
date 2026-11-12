// ---
// title: practice/09_junit_in_action/02_exploring_core_junit/02_assumptions/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static boolean assumeEnvironment(boolean isCi) {
        return isCi;
    }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action 2.2] 환경 가정 검사 완료");
    }
}
