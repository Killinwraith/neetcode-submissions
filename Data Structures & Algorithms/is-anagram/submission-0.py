class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        seen = [0]*26
        
        for n in range(0,len(s)):
            seen[ord(s[n].lower()) - 97] += 1
            seen[ord(t[n].lower()) - 97] -= 1
            

        return seen == [0]*26