class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1]*len(nums)
        suf = [1]*len(nums)
        output = []
        for i in range (1, len(nums), +1):
            pre[i]=(pre[i-1]*nums[i-1])
        for i in range(len(nums)-2, -1, -1):
            suf[i]=(suf[i+1]*nums[i+1])
        for i in range(len(nums)):
            total = pre[i] * suf[i]            
            output.append(total)
        return output 
            