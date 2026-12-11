class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen_letters = set()
        max_length = 0
        pointer1, pointer2 = 0, 0

        while pointer1 <= pointer2 and pointer2 < len(s):
            if s[pointer2] not in seen_letters:
                seen_letters.add(s[pointer2])
                max_length = max(max_length, pointer2-pointer1+1)
                pointer2 += 1
                
            else:
                seen_letters.remove(s[pointer1])
                pointer1 += 1 

        return max_length