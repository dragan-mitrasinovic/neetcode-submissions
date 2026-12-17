class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_count = defaultdict(int)
        max_count, result = 0, 0
        left = 0

        for right in range(len(s)):
            char_count[s[right]] += 1
            max_count = max(max_count, char_count[s[right]])

            while (right - left + 1) - max_count > k:
                char_count[s[left]] -= 1
                left += 1
            
            result = max(result, right - left + 1)
        
        return result