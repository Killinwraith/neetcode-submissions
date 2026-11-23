class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # V1 -> 
        # counts = {}

        # for i in nums:
        #     counts[i] = 1 + counts.get(i, 0)
        
        # arr = []
        # for num, cnt in counts.items():
        #     arr.append([cnt, num])
        # arr.sort()

        # res = []
        # while len(res) < k:
        #     res.append(arr.pop()[1])
        # return res


        # V2 -> 

        counts = {}
        freq = [[] for i in range(len(nums)+1 )] # basically create a array of n+1 empty lists Ex: [[], [], [], ...]

        # count all the Frequencies
        for i in nums:
            counts[i] = 1 + counts.get(i, 0)

        # save all num into the freq buckets
        for num, cnt in counts.items():
            freq[cnt].append(num)
        

        res = []
        for i in range(len(freq) - 1, 0, -1):
            # bucket = freq[i]
            for j in freq[i]:
                res.append(j)
                if len(res) == k:
                    return res


        return res
        




