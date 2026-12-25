class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candi=0
        count=0
        for i in nums:
            if count==0:
                candi=i
            if i==candi:
                count+=1
            else:
                count-=1
        return candi