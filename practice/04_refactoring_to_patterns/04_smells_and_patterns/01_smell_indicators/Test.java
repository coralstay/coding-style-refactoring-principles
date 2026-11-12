// ---
// title: practice/04_refactoring_to_patterns/04_smells_and_patterns/01_smell_indicators/Test.java
// description: 《패턴을 활용한 리팩터링》(Joshua Kerievsky 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        if (!"StrategyOrState".equals(Main.getPatternForSmell("ConditionalComplexity"))) throw new AssertionError();
        System.out.println("PASS: 4.1 Test");
    }
}
