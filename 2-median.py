"""
2. Median of Two Sorted Arrays
Solved
Hard
Topics
premium lock icon
Companies
Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.

The overall run time complexity should be O(log (m+n)).
"""



class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        merged = nums1 +nums2
        merged.sort()
        n=len(merged)
        mid=n//2

        if n%2==0:
            num=((merged[mid-1]+merged[mid])/2.0)
            return num
        else:
            num=(merged[mid])
            return num
        

        """
        when a number is divided /-gives a float(true division)
                                 //-gives an integer(floor division)

        when a number is divided by a whole number it gives an integer,
        to force a float division add the decimal                         
        """