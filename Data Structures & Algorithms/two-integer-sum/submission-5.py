class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for index, number in enumerate(nums):
            diff = target-number
            if diff in map:
                return[min(index, map[diff]), max(index, map[diff])] 
            map[number] = index  
        return[6,7]
        