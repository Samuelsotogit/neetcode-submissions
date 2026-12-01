class Solution:
    def reverseWords(self, s: str) -> str:
        reversed_string = s[::-1]
        reversed_list = reversed_string.split()
        sorted_list = list(reversed(reversed_list))
        result = " ".join(sorted_list)
        return result

