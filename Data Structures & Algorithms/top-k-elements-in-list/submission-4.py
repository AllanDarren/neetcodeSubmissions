class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numbersOccurences = {}
        association = [[] for _ in range(len(nums) + 1)]
        res = []

        for n in nums:

            if n not in numbersOccurences:
                numbersOccurences[n] = 1

            else:
                numbersOccurences[n] += 1

        
        for n, occ in numbersOccurences.items():
            association[occ].append(n)

        for i in range(len(association) - 1, 0, -1):

            for n in association[i]:

                if len(res) ==  k:
                    return res

                res.append(n)

        return res