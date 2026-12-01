class Solution:
    def encode(self, strs: list[str], _chr=chr, _len=len) -> str:
        return "".join([_chr(_len(s)) + s for s in strs])

    def decode(self, s: str, _ord=ord, _len=len) -> list[str]:
        res = []
        append = res.append
        i = 0
        n = _len(s)
        while i < n:
            end = i + 1 + _ord(s[i])
            append(s[i + 1 : end])
            i = end
        return res
