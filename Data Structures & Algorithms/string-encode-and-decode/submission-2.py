class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for item in strs:
            encoded.append(str(len(item))+"#"+item)
        
        return "".join(encoded)


    def decode(self, s: str) -> List[str]:
        
        decoded = []
        curLen = 0
        i,j = 0,0

        while i < len(s):
            if j <len(s) and s[j] == "#":
                curLen = int(s[i:j])
                decoded.append(s[j+1:j+1+curLen])
                i = j+1+curLen
                j = i
            
            j += 1

        return decoded
        '''
        So say we have "5#Hello5#world"

        current position i = 0
        look for the first # : j = 1
        curLen = int(str[i:j]) == 5

        decoded.append(str[j+1,j+1+curLen])

        i = j+1+curLen

        ....continue
        

        '''

        
        