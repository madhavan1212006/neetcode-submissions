class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        l=[]
        
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        m=0
        while k>0:
            maxf=-1
            maxk=None
            for i,v in d.items():
                if v>maxf:
                    maxf=v
                    maxk=i
            l.append(maxk)
            del d[maxk]
            k-=1
        return l

        


        