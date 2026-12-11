class Solution:
    def search(self, nums: list[int], target: int) -> int:
        #set the starting values
        l=0
        r=len(nums)-1
        #[1]
        while l<=r:
            #find the middle point
            mid = (l+r)//2
            if target==nums[mid]:
                return mid
            #left sorted    
            if nums[l] <= nums[mid]:
                if target>nums[mid] or target<nums[l]:  
                    l=mid+1
                else:
                    r = mid-1
            #right sorted
            else:
                if target<nums[mid] or target>nums[r]:
                    r=mid-1
                else:
                    l=mid+1
        return -1
            
