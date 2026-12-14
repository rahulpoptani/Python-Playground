'''
You are given an array arr of size n consisting of non-empty strings.

Find a string array answer of size n such that:

answer[i] is the shortest substring of arr[i] that does not occur as a substring in any other string in arr. If multiple such substrings exist, answer[i] should be the lexicographically smallest. And if no such substring exists, answer[i] should be an empty string.
Return the array answer.

Example 1:
Input: arr = ["cab","ad","bad","c"]
Output: ["ab","","ba",""]
Explanation: We have the following:
- For the string "cab", the shortest substring that does not occur in any other string is either "ca" or "ab", we choose the lexicographically smaller substring, which is "ab".
- For the string "ad", there is no substring that does not occur in any other string.
- For the string "bad", the shortest substring that does not occur in any other string is "ba".
- For the string "c", there is no substring that does not occur in any other string.

Example 2:
Input: arr = ["abc","bcd","abcd"]
Output: ["","","abcd"]
Explanation: We have the following:
- For the string "abc", there is no substring that does not occur in any other string.
- For the string "bcd", there is no substring that does not occur in any other string.
- For the string "abcd", the shortest substring that does not occur in any other string is "abcd".
'''

from Common.Tags import ARRAY, HASHMAP, STRING
from typing import List
from collections import Counter

def shortestSubstrings(arr: List[str]) -> List[str]:
    cnt = Counter()
    for s in arr:
        subs = {s[i:j] for i in range(len(s)) for j in range(i+1, len(s)+1)}
        cnt.update(subs)

    res = []
    for s in arr:
        best = ""
        for i in range(len(s)):
            for j in range(i+1, len(s)+1):
                sub = s[i:j]
                if cnt[sub] == 1 and (
                    not best
                    or len(sub) < len(best)
                    or (len(sub) == len(best)) and sub < best
                ):
                    best = sub
        res.append(best)
    return res

print(shortestSubstrings(["cab","ad","bad","c"]))
print(shortestSubstrings(["abc","bcd","abcd"]))