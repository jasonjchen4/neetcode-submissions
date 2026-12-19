class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        array = [[] for _ in range(len(nums)+1)]
        myd = dict()
        for num in nums:
            myd[num] = myd.get(num,0)+1
        for key in myd.keys():
            array[myd[key]].append(key)
        output = []
        for i in range(len(array)-1, 0, -1):
            for num in array[i]:
                output.append(num)
            if len(output)==k:
                return output 
        


        