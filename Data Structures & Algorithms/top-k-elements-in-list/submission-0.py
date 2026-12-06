class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for n in nums:
            d[n]=d.get(n,0)+1
        sorted_d=sorted(d,key=d.get,reverse=True)
        return sorted_d[:k]