import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_map = {}
        for i in nums:
            if i not in num_map:
                num_map[i] = 1
            else:
                num_map[i] += 1
        
        filtered_map = heapq.nlargest(k, num_map.items(), key = lambda item: item[1])

        return [ num for num, count in filtered_map]
            

        