class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        typeshit = []

        for i , num in enumerate(nums):
            typeshit.append([num,i])

        typeshit.sort()

        l , r = 0 , len(nums)-1
        sum = typeshit[l][0]+typeshit[r][0]
        
        while(l<r):
            if(sum<target):
                l+=1
                sum = typeshit[l][0]+typeshit[r][0]
            elif(sum>target):
                r-=1
                sum = typeshit[l][0]+typeshit[r][0]
            else:
                return [min([typeshit[l][1],typeshit[r][1]]),max([typeshit[l][1],typeshit[r][1]])]