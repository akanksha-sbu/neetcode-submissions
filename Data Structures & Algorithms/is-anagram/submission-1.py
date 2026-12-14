class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        length = len(s)
        if length != len(t):
            return False

        map_s = {}
        map_t = {}

        for index in range(length):
            char_s, char_t = s[index], t[index]
            map_s[char_s] = map_s.get(char_s, 0) + 1
            map_t[char_t] = map_t.get(char_t, 0) + 1

        for k, v in map_s.items():
            if k not in map_t or v != map_t[k]:
                return False
        
        return True
