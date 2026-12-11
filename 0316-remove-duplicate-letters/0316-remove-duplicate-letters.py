class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last={}
        for i in range(len(s)):
            last[s[i]]=i
        
        stack=[]
        seen=set()
        
        for i in range(len(s)):
            c=s[i]
            if c in seen:
                continue
            while len(stack) > 0 and stack[-1] > c and last[stack[-1]] > i:
                removed = stack.pop()
                seen.remove(removed)
            stack.append(c)
            seen.add(c)

        res = ""
        for ch in stack:
            res+=ch
        return res