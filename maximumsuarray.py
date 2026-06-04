class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        csum = 0
        msum = nums[0]
        for num in nums:
            csum += num
            if csum >msum:
                msum=csum
            if csum <0:
                csum=0
        return msum   

""" Given an integer array nums, find the subarray with the largest sum, and return its sum.

 

Example 1:

Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6. """