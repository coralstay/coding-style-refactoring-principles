// ---
// title: practice/04_refactoring_to_patterns/05_creation_refactorings/01_core_example/Test.java
// description: 《패턴을 활용한 리팩터링》(Joshua Kerievsky 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.Loan l = Main.Loan.createTermLoan(500.0);
        if (l.getCommitment() != 500.0) throw new AssertionError();
        System.out.println("PASS: Ch 05 Test");
    }
}
