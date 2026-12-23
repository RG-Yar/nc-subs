class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_length = len(nums)
        for i in range(num_length):
            j = i + 1
            while j < num_length:
                if nums[i] + nums[j] != target:
                    j += 1
                else:
                    return [i, j]
                
        

        