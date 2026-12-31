class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def mergesort(arr):
            mid=len(arr)//2
            if len(arr)<=1:
                return arr,0
            else:
                left,c1=mergesort(arr[:mid])
                right,c2=mergesort(arr[mid:])
            j=0
            count=0
            for i in range(len(left)):
                while j<len(right) and left[i]>2*right[j]:
                    j+=1
                count+=j
            return sorted(left+right),c1+c2+count
        _,ans=mergesort(nums)
        return ans

        # x=0
        # for i in range(len(nums)):
        #     for j in range(len(nums)-1,i,-1):
        #         if nums[i]>2*nums[j]:
        #             x+=1
        # return x