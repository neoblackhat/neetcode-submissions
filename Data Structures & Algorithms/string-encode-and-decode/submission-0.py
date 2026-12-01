class Solution:
    def encode(self, strs: list[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> list[str]:
        res = []
        append = res.append
        find = s.find
        i = 0
        n = len(s)
        while i < n:
            j = find("#", i)
            length = int(s[i:j])
            i = j + 1 + length
            append(s[j + 1 : i])
        return res
