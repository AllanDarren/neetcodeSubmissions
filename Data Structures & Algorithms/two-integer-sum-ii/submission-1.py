class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #[2,4,3,4] target = 7 O(n)
        # space -> O(1)

        l = 0
        r = len(numbers) - 1
        while l < r:
            summ = numbers[l] + numbers[r]
            if summ == target:
                return [l + 1, r + 1]
            if summ > target:
                r -= 1
            else:
                l += 1
        





        


        