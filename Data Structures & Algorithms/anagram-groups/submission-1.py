class Solution:

    def getAlphabetCount(self, word:str) -> tuple:

        cntr = [0]*26 # kept at 26 since only lowercase english letters
        for i in word:
            pos = ord(i) - ord('a')
            cntr[pos] += 1

        return tuple(cntr)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        tracker = {}

        for word in strs:
            key = self.getAlphabetCount(word)
            if key not in tracker:
                tracker[key] = []
            tracker[key].append(word)
        
        return list(tracker.values())
        
    

