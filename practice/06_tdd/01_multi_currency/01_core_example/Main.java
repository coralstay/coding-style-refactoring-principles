// ---
// title: practice/06_tdd/01_multi_currency/01_core_example/Main.java
// description: 《테스트 주도 개발 (TDD)》(Kent Beck 저, 인사이트)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static class Dollar {
        public int amount;
        public Dollar(int amount) { this.amount = amount; }
        public Dollar times(int multiplier) { return new Dollar(amount * multiplier); }
    }
    public static void main(String[] args) {
        Dollar five = new Dollar(5);
        Dollar product = five.times(2);
        System.out.println("[TDD Ch 1] $5 * 2 = $" + product.amount);
    }
}
