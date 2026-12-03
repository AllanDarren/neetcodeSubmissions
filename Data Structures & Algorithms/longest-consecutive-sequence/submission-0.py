class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNums = set(nums)
        maxLength = 0

        for num in setNums:
            if num - 1 not in setNums:
                length = 1
                while num + 1 in setNums:
                    length += 1
                    num += 1
                
                maxLength = max(length, maxLength)
        
        return maxLength