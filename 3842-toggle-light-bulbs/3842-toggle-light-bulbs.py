class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        for i in bulbs:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        res=[]
        for i in freq:
            if freq[i]%2==1:
                res.append(i)
        res.sort()
        return res