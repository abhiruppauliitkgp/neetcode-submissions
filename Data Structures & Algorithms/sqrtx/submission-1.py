class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0 
        r = x

        while(l<=r):
            mid = (l+r)//2
            squared = mid*mid

            if(squared>x):
                r = mid-1
            elif(squared<x and (mid+1)*(mid+1)<=x):
                l = mid+1
            else:
                return mid
