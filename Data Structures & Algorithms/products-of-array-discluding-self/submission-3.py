class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeroes = 0
        total = 1 
        index = 0; 
        for i, num in enumerate(nums):
            if num==0:
                zeroes+=1
                index = i 
            else:
                total *=num
        if (zeroes>1):
            return [0]*len(nums)
        if (zeroes==0):
            output = [0]*len(nums)
            for i in range(len(nums)):
                dsd = int( int(total) /int(nums[i]))
                output[i]  = dsd
            return output
        output = [0]*len(nums)
        for i in range(len(nums)):
            if (i == index):
                output[i] =int(total)
            else:
                output[i] = 0 
        return output 
        
            