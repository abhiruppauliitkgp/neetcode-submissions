class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zerocheck = 0

        for num in nums:
            if(num==0):
                zerocheck+=1
                continue

            product*=num

        result = []

        if(zerocheck == 0):
            for i in range (0,len(nums)):
                result.append(product//nums[i])
        elif(zerocheck==1):
            if(len(nums)==1):
                return [0]
            else:
                for i in range (0,len(nums)):
                    if(nums[i]==0):
                        result.append(product)
                    else:
                        result.append(0)
        else:
            for i in range (0,len(nums)):
                result.append(0)

        return result
