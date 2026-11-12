// ---
// title: practice/08_pragmatic_unit_testing/07_correct/correct_02_ordering/Main.java
// description: 《자바와 JUnit을 활용한 실용주의 단위 테스트》(Jeff Langr 저, 길벗)
// authors: [coralstay]
// license: AGPL-3.0-only
// status: draft
// created_date: '2026-11-12'
// updated_date: '2026-11-12'
// ---

import java.util.*;
public class Main {
    public static boolean isSortedAsc(List<Integer> list) {
        for (int i = 1; i < list.size(); i++) {
            if (list.get(i - 1) > list.get(i)) return false;
        }
        return true;
    }
    public static void main(String[] args) {
        System.out.println("[CORRECT: Ordering] 정렬 검사: " + isSortedAsc(Arrays.asList(1, 2, 3)));
    }
}
