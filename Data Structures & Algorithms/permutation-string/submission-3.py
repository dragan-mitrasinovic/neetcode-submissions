class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        counter_1 = [0] * 26
        for char in s1:
            counter_1[ord(char) - ord('a')] += 1
        
        counter_window = [0] * 26
        for char in s2[:len(s1)]:
            counter_window[ord(char) - ord('a')] += 1

        matches = 0
        for i in range(26):
            if counter_1[i] == counter_window[i]:
                matches += 1
        
        if matches == 26:
                return True
        
        left, right = 0, len(s1)
        while right < len(s2):
            print(f"Matches: {matches}, left: {left}, right: {right}")

            counter_window[ord(s2[left]) - ord('a')] -= 1
            if counter_window[ord(s2[left]) - ord('a')] == counter_1[ord(s2[left]) - ord('a')]:
                matches += 1
            elif counter_window[ord(s2[left]) - ord('a')] + 1 == counter_1[ord(s2[left]) - ord('a')]:
                matches -= 1
            
            left += 1

            counter_window[ord(s2[right]) - ord('a')] += 1
            if counter_window[ord(s2[right]) - ord('a')] == counter_1[ord(s2[right]) - ord('a')]:
                matches += 1
            elif counter_window[ord(s2[right]) - ord('a')] - 1 == counter_1[ord(s2[right]) - ord('a')]:
                matches -= 1
            
            right += 1

            if matches == 26:
                return True
        
        return False