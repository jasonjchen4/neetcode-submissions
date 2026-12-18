class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sorted_list = sorted(enumerate(nums), key = lambda x: x[1])
        small = 0
        big = len(nums)-1
        smallI=sorted_list[small][0]
        bigI=sorted_list[big][0]
        while(sorted_list[small][1]+sorted_list[big][1]!=target):
            if(sorted_list[small][1]+sorted_list[big][1]>target):
                big-=1
                bigI = sorted_list[big][0]
            else:
                small+=1
                smallI = sorted_list[small][0]
        if smallI<bigI:
            return [smallI, bigI]
        return [bigI, smallI]