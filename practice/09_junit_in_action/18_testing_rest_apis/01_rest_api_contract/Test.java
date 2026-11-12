// ---
// title: practice/09_junit_in_action/18_testing_rest_apis/01_rest_api_contract/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.ApiResponse res = new Main.ApiResponse();
        if (res.statusCode != 200 || !res.body.contains("OK")) throw new AssertionError();
        System.out.println("PASS: 18.1 Test");
    }
}
