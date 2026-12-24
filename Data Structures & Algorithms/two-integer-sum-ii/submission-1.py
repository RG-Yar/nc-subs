class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # for num in range(len(numbers)):
        #     first = num
        #     next = num + 1
        #     while next < len(numbers):
        #         if numbers[first] + numbers[next] == target:
        #             return [ first+1, next+1]
        #         else:
        #             next += 1
        # return []

        left = 0
        right = len(numbers) - 1
        while left < right:
            sum_numbers = numbers[left] + numbers[right]
            if sum_numbers == target:
                return [ left+1, right+1]
            elif sum_numbers < target:
                left += 1
            else:
                right -= 1
        return []

            
        