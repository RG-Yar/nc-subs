class Solution:
    def isValid(self, s: str) -> bool:
        bracket_map = { ")" : "(", "]" : "[", "}" : "{" }

        bracket_list = []

        for char in s:
            if char in bracket_map:
                if len(bracket_list) == 0:
                    return False
                if bracket_list.pop() != bracket_map[char]:
                    return False
            else:
                bracket_list.append(char)

        return bracket_list == []

        