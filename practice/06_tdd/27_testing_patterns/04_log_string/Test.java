// ---
// title: practice/06_tdd/27_testing_patterns/04_log_string/Test.java
// description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.TemplatePipeline p = new Main.TemplatePipeline();
        p.execute();
        if (!"A B".equals(p.getLog())) {
            throw new AssertionError("Expected 'A B' but got: " + p.getLog());
        }
        System.out.println("PASS: 27.4 Log String");
    }
}
