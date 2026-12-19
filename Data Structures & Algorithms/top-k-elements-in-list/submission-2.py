import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        array = [[] for _ in range(len(nums)+1)]
        myd = dict()
        for num in nums:
            myd[num] = myd.get(num,0)+1
        for key in myd.keys():
            array[myd[key]].append(key)
        i=0
        z =len(nums) 
        output = []
        while (i<k):
            if(len(array[z])>0):
                for j in range(len(array[z])):
                    output.append(array[z][j])
                    i+=1
            z-=1
        return output 
        
        


        