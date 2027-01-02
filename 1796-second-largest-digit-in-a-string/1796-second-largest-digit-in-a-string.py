class Solution:
    def secondHighest(self, s: str) -> int:
        digits=re.findall(r"[0-9]",s)
        numset=set()
        for i in digits:
            numset.add(int(i))
        numlist=list(numset)
        numlist.sort()
        if len(numlist)<2:
            return -1
        return numlist[-2]