class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words=sentence.split(" ")
        prefix_len=len(searchWord)
        index=1
        for word in words:
            if len(word) >= prefix_len:
                if word[:prefix_len] == searchWord:
                    return index
            index+=1
        return -1