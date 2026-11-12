// ---
// title: practice/08_pragmatic_unit_testing/07_correct/02_conformance_format/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (!Main.isValidEmail("martin.fowler@thoughtworks.com")) throw new AssertionError();
        if (Main.isValidEmail("plainaddress")) throw new AssertionError();
        if (Main.isValidEmail("@missingusername.com")) throw new AssertionError();
        if (Main.isValidEmail(null)) throw new AssertionError();
        System.out.println("PASS: 7.1 Conformance");
    }
}
