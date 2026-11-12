// ---
// title: practice/08_pragmatic_unit_testing/13_testing_tough_stuff/01_multithreading_and_db/Test.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.ThreadSafeCounter c = new Main.ThreadSafeCounter();
        c.increment();
        c.increment();
        if (c.get() != 2) throw new AssertionError();
        System.out.println("PASS: 13.1 Test");
    }
}
