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
        # print(s)
        while i < n:
            j = i
            while s[j] != '#':
                j += 1
            l = int(s[i : j])
            word = s[j + 1: j + l + 1]
            result.append(word)
            i = j + l + 1
        return result