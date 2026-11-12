// ---
// title: practice/09_junit_in_action/11_database_layer_testing/01_in_memory_db/Test.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Test {
    public static void main(String[] args) {
        Main.DatabaseStub db = new Main.DatabaseStub();
        db.insert(42, "Item");
        if (!db.find(42).equals("Item")) throw new AssertionError();
        System.out.println("PASS: 11.1 Test");
    }
}
