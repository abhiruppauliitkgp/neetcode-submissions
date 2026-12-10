class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1

        s=s.lower()

        while left < right:
            while(s[left] not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789" and left<right):
                left+=1

            while(s[right] not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789" and left<right):
                right-=1

            if(s[left]!=s[right]):
                return False

            left+=1
            right-=1

        return True



        