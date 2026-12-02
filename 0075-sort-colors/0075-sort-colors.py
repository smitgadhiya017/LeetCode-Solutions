class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeros = 0
        ones = 0
        twos = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                zeros += 1
            elif nums[i] == 1:
                ones += 1
            else:
                twos += 1

        number = 0
        for i in range(zeros):
            nums[number] = 0
            number += 1
        
        for i in range(ones):
            nums[number] = 1
            number += 1
        
        for i in range(twos):
            nums[number] = 2
            number += 1

        