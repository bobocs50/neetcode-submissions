class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        check_list = []


        for i in range(len(nums)):
            if nums[i] not in check_list:
                check_list.append(nums[i])
            else:
                return True
                
        return False
