/**
 * 49. Group Anagrams
 * https://leetcode.com/problems/group-anagrams/
 *
 * Difficulty: Medium
 * Approach: Sort each string as key for grouping
 * Time: O(NK log K) | Space: O(NK)
 */

import java.util.*;

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> map = new HashMap<>();
        for (String s : strs) {
            char[] arr = s.toCharArray();
            Arrays.sort(arr);
            String key = new String(arr);
            map.computeIfAbsent(key, k -> new ArrayList<>()).add(s);
        }
        return new ArrayList<>(map.values());
    }
}
