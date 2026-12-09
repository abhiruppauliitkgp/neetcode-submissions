class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for word in strs:
            result += word + "^&holy"

        return result

    def decode(self, s: str) -> List[str]:
        lists = s.split("^&holy")

        lists.pop()

        return lists
