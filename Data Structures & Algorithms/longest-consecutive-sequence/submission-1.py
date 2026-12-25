class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0 
        my_set = set(nums)
        starters = set()
        for num in my_set:
            if num-1 not in my_set:
                starters.add(num)
        max = 1 
        for starter in starters:
            anum = starter+1
            counter = 1
            while (anum in my_set):
                counter+=1
                anum +=1
            if counter>max:
                max = counter 
        return max



