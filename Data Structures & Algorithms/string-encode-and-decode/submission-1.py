class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res = res + f"{len(s)}" + "#" + s
        
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        
        # 1 - Find the First digit - i
        # 2 - find the First "#" - j
        # 3 - curStringLen = s[i:j+1]
        # 4 - string = s[j+1, j + 1 + curStringLen + 1 ]
        # 5 - res.append(string)
        # 6 - i = j + 1 + curStringLen + 1 

        i=0
        while i < len(s):
            curStringLen = 0
            if s[i].isdigit():
                j = i
                while s[j+1].isdigit() and s[j+1] != "#":
                    j +=  1
                curStringLen = int(s[i:j+1])
            start = j+1
            end = start + curStringLen + 1
            res.append(s[start+1: end])
            i=end

        return res

        
             

            
        