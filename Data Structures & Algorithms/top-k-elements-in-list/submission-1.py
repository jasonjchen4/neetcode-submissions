import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myd = dict()
        pq = []
        for num in nums:
            myd[num] = myd.get(num,0)+1
        for key in myd.keys():
            heapq.heappush(pq, (myd[key], key))
            if (len(pq)>k):
                heapq.heappop(pq)
        output = []
        for i in range(k):
            output.append(heapq.heappop(pq)[1])
        return output 
        
        


        