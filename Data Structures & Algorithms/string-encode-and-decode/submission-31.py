class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for word in strs:
            encoded += str(len(word)) + "!" + word

        return encoded


    def decode(self, s: str) -> List[str]:
        res = []
        print(s)
        i = 0
        while i < len(s):
            j = i
            size = 0
            while s[j] != "!":
                j += 1
            print(i, j)
            size = int(s[i: j])
            res.append(s[j + 1: j + 1 + size])
            i = j + 1 + size


        return res
