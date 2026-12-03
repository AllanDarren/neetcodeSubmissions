class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # O(k*n) -> time
        # O(n) -> space
        #[1,2,3,4] k =
        if len(nums) > 1:
            nums2 = nums.copy() * (math.ceil((k / (len(nums) - 1))))
        else:
            nums2 = nums.copy() * k

        for i in range(len(nums2) - 1, len(nums2) - 1 - k, -1):

            nums.insert(0,nums2[i])
            nums.pop()
        