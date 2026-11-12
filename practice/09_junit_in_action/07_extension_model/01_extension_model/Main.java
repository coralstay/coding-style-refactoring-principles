// ---
// title: practice/09_junit_in_action/07_extension_model/01_extension_model/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public interface CustomExtension { void beforeTest(); }
    public static void main(String[] args) {
        System.out.println("[JUnit in Action 7.1] Extension Model 인터셉터 준비 완료");
    }
}
