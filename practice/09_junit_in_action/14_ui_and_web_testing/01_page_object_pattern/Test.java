// ---
// title: practice/09_junit_in_action/14_ui_and_web_testing/01_page_object_pattern/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.LoginPageModel page = new Main.LoginPageModel();
        if (!page.submit("admin", "secret")) throw new AssertionError();
        if (page.submit("admin", "wrong")) throw new AssertionError();
        System.out.println("PASS: 14.1 Test");
    }
}
