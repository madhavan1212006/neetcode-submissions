class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l={}
        d=[]
        for i,v in enumerate(nums):
            if target-v not in l:
                l[v]=i
            else:
                d.append(l[target-v])
                d.append(i)
        return d


            





        
        



            

        