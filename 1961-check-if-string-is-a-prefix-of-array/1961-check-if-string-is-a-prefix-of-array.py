class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix=""
        Targetlength=len(s)
        for i in words:
            prefix+=i
            if prefix==s:
                return True
            if len(prefix) >= Targetlength:
                return False
        return False