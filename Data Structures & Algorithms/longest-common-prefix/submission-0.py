class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        longest = ""
        strs.sort()

        index = 0

        for i in range (len(strs[0])):
            if strs[0][i]==strs[-1][i]:
                index+=1
            else:
                break

        longest = strs[0][:index]

        return longest

        



        