class Solution:
    def maxArea(self, heights: List[int]) -> int:
        p1 = 0
        p2 = len(heights)-1
        waterstore = (p2-p1)*min(heights[p1],heights[p2])

        while(p2>p1):
            waterstore = max(waterstore,(p2-p1)*min(heights[p1],heights[p2]))
            if(heights[p1]>=heights[p2]):
                p2-=1
            else:
                p1+=1

        return waterstore
            
        