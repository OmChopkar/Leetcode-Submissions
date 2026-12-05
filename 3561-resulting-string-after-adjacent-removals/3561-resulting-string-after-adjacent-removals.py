class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for i in s:
            if stack:
                dif=abs(ord(i)-ord(stack[-1]))
                if dif==1 or dif==25:
                    stack.pop()
                    continue
            stack.append(i)
        return "".join(stack)