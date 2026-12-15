class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        longest_substr = 0
        chars_appeared = set()

        while right < len(s):
            while s[right] in chars_appeared:
                chars_appeared.remove(s[left])
                left += 1

            chars_appeared.add(s[right])
            longest_substr = max(longest_substr, right - left + 1)
            right += 1
        
        longest_substr = max(longest_substr, right - left)
        return longest_substr