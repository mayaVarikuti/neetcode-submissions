class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1 = {}
        map2 = {}

        if (len(t) != len(s)):
            return False
        else :
            for i, char in enumerate(s): 
                map1[char] = map1.get(char, 0) + 1
                map2[t[i]] = map2.get(t[i], 0) + 1

            if (map1 != map2):
                return False
        
        return True