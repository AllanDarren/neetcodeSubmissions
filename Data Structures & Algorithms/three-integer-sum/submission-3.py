class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sortedNums = sorted(nums)
        res = set()
        
        for i,n in enumerate(sortedNums):

            if i > 0 and sortedNums[i - 1] == n:
                continue

            dic = {}
            for m in sortedNums[i + 1: ]:
                c = m + n
                comp = -c

                if(m in dic):
                    res.add((n, m, dic[m]))
                
                dic[comp] = m

        return [list(group) for group in res]

