class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0,len(heights)-1
        maxarea=0
        while l<r:
            width=r-l
            minheight=min(heights[r],heights[l])
            area=width*minheight 
            if area>maxarea:
                maxarea=area
            
            if heights[r] == heights[l]:
                l+=1

            if minheight==heights[l]:
                l+=1

            if minheight==heights[r]:
                r-=1

        return maxarea