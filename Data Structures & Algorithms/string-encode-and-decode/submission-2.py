class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for word in strs:
            result.append(str(len(word)))
            result.append("#")
            result.append(word)
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result, n, i = [], len(s), 0
        while i < n:
            j = i
            while s[j] != '#':
                j += 1
            l = int(s[i : j])
            result.append(s[j + 1: j + l + 1])
            # +1 for start index of next word
            i = j + l + 1
        return result