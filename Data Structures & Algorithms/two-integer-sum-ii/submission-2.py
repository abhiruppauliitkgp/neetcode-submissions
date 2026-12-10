class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        pointer1 , pointer2 = 0 , len(numbers)-1

        sum = numbers[pointer1] + numbers[pointer2]

        while(True):
            if(sum>target):
                pointer2-=1
                sum = numbers[pointer1] + numbers[pointer2]
            elif(sum<target):
                pointer1+=1
                sum = numbers[pointer1] + numbers[pointer2]
            else:
                break

        ans = [pointer1+1,pointer2+1]
        return ans
        