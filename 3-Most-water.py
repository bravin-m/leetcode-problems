
'''3. Container With Most Water
Solved
Medium
Topics
premium lock icon
Companies
Hint
You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.'''

class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        left,right=0,len(height)-1
        maxarea=0
        
        while left<right:
            h=min(height[left],height[right])
            width=right-left
            area=width*h

            maxarea=max(area,maxarea)

            if height[left]<height[right]:
                left +=1
            else:
                right -=1

        return maxarea                
            
'''this was a tricky one,learnt
the two pointer problem,quite a good solution wich is liner and not quadratic'''
        