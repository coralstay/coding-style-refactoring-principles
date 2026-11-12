// ---
// title: practice/09_junit_in_action/11_database_layer_testing/01_core_example/Main.java
// description: 《JUnit in Action 3판》(Cătălin Tudose 저, 제이펍)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

public class Main {
    public static class InMemoryDb {
        private int count = 0;
        public void insert() { count++; }
        public int count() { return count; }
    }
    public static void main(String[] args) {
        InMemoryDb db = new InMemoryDb();
        db.insert();
        System.out.println("[JUnit in Action Ch 11] DB 카운트: " + db.count());
    }
}
