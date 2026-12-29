class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        x=[]
        i,j=0,0
        nums1.sort()
        nums2.sort()
        while i<len(nums1) and j <len(nums2):
            if nums1[i]<nums2[j]:
                i+=1
            elif nums2[j]<nums1[i]:
                j+=1
            else:
                if not x or x[-1]!=nums1[i]:
                    x.append(nums1[i])
                i+=1
                j+=1
        return x