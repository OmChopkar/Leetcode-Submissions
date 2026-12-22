class Solution:
    def stringMatching(self, words: list[str]) -> list[str]:
        n = len(words)
        for i in range(n):
            for j in range(i + 1, n):
                if len(words[i]) > len(words[j]):
                    words[i], words[j] = words[j], words[i]
        result = []
        for i in range(n):
            found = False
            for j in range(i + 1, n):
                if len(words[i]) < len(words[j]):
                    if words[i] in words[j]:
                        found = True
                        break
            if found:
                result.append(words[i])
        return result