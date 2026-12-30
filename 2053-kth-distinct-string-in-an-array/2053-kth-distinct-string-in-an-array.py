class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        res=[]
        for ele in arr:
            if ele in freq:
                freq[ele]+=1
            else:
                freq[ele]=1
        for ele in arr:
            if freq[ele] == 1:
                res.append(ele)
        if len(res) < k:
            return ""
        else:
            return res[k - 1]