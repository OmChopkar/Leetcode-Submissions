class Solution:
    def longestPalindrome(self, s: str) -> int:
        s_dict={}
        for i in s:
            if i not in s_dict:
                s_dict[i]=1
            else:
                s_dict[i]+=1
        length=0
        has_odd=False
        for count in s_dict.values():
            length += (count // 2) * 2
            if count % 2 == 1:
                has_odd = True
        if has_odd:
            length += 1
        return length