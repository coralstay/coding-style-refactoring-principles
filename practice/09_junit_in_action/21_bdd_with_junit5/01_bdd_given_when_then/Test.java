// ---
// title: practice/09_junit_in_action/21_bdd_with_junit5/01_bdd_given_when_then/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.ShoppingCart cart = new Main.ShoppingCart();
        cart.addItem();
        if (cart.getItemCount() != 1) throw new AssertionError();
        System.out.println("PASS: 21.1 Test");
    }
}
