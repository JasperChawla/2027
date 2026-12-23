class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []

        for i in range(len(nums)):
            left_product = 1
            right_product = 1

            for x in nums[:i]:
                left_product *= x

            for x in nums[i+1:]:
                right_product *= x

            ans.append(left_product * right_product)

        return ans