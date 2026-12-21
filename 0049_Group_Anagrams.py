
"""
Problem: Group Anagrams
LeetCode: 49
Difficulty: Medium

Topic:
- Strings
- Hashing
- Frequency Counting

Approach:
- Create a dictionary to group words with identical character frequencies.
- For each word, build a frequency dictionary of its characters.
- Convert the sorted frequency dictionary items into a tuple.
- Use this tuple as the key because tuples are immutable and hashable.
- Words with the same character frequencies will have the same key.
- Use setdefault() to create a group if the key does not exist,
  then append the word to that group.
- Return all grouped anagrams.

Time Complexity: O(n * k log k)
Space Complexity: O(n * k)

Where:
- n = number of words
- k = maximum length of a word
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            freq = {}

            for ch in word:
                freq[ch] = freq.get(ch, 0) + 1

            key = tuple(sorted(freq.items()))
            groups.setdefault(key, []).append(word)

        return list(groups.values())
