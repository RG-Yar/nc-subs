from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_of_dicts = {}
        for i in strs:
            ang_dict = {}
            for j in i:
                if j in ang_dict:
                    ang_dict[j] += 1
                else:
                    ang_dict[j] = 1
            key = tuple(sorted(ang_dict.items()))
            if key not in dict_of_dicts:
                dict_of_dicts[key] = [i]
            else:
                dict_of_dicts[key].append(i)
        return list(dict_of_dicts.values())