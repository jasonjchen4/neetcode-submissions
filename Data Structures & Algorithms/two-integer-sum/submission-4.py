class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for index, number in enumerate(nums):
            map[number] = index 
        for i, n in enumerate(nums):
            diff = target-n 
            if diff in map and map[diff]!=i:
                return[min(i, map[diff]), max(i, map[diff])] 
        return[6,7]
        