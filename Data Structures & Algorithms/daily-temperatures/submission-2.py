from typing import List

# class Solution:
#     def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
#         result = []

#         for i in range(len(temperatures)):
#             j = i + 1
#             while j < len(temperatures):
#                 if temperatures[j] > temperatures[i]:
#                     result.append( j - i)
#                     break
#                 else:
#                     j += 1
#             if len(result) < i + 1 :
#                 result.append(0)
#         return result

from typing import List


class Solution:

  def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
    result = [0] * len(temperatures)
    stack = []  # Stores indices of unresolved days

    for i, temp in enumerate(temperatures):
      while stack and temp > temperatures[stack[-1]]:
        prev_i = stack.pop()
        result[prev_i] = i - prev_i
      stack.append(i)

    return result

            


        