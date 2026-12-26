from collections import Counter
import heapq

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        map = Counter(nums)

        result = heapq.nlargest(1, map.items(), key = lambda item: item[1])
        return result[0][0]

        