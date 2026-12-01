class Solution:
    def encode(self, strs: list[str]) -> str:
        return "".join(f"{chr(len(s))}{s}" for s in strs)

    def decode(self, s: str) -> list[str]:
        res = []
        append = res.append
        i = 0
        n = len(s) 
        while i < n:
            length = ord(s[i])
            i += 1
            append(s[i : i + length])
            i += length
        return res