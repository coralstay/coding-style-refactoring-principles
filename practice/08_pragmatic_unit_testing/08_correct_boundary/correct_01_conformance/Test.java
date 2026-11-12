// ---
// title: practice/08_pragmatic_unit_testing/08_correct_boundary/correct_01_conformance/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        assert EmailValidator.isValid("user@test.org");
        // 포맷 불일치 경계값들
        assert !EmailValidator.isValid(null);
        assert !EmailValidator.isValid("");
        assert !EmailValidator.isValid("plainaddress");
        assert !EmailValidator.isValid("@missingusername.com");
        assert !EmailValidator.isValid("username@.com");
        System.out.println("PASS: 8.1 CORRECT Conformance");
    }
}
