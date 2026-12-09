class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()

        storechain = 1
        storemax = 1

        for i in range (1,len(nums)):
            if(nums[i]==nums[i-1]+1):
                storechain+=1
            elif(nums[i]==nums[i-1]):
                storechain+=0
            else:
                storemax = max(storemax,storechain)
                storechain = 1

        storemax = max(storemax,storechain)

        if(nums==[]):
            return 0
        else:
            return storemax
