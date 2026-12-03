class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNums = set(nums)
        res = 0

        for n in nums:
            m = n

            if m - 1 not in setNums:
                actualSeq = 1
                m += 1
                while m in setNums:
                    print(m)
                    actualSeq += 1
                    m += 1
                
                if actualSeq > res:


                    res = actualSeq

        return res


