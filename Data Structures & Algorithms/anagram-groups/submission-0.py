class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ALPHABET = "abcdefghijklmnopqrstuvwxyz"
        groups = defaultdict(list)
        for word in strs:
            key = bytes(word.count(c) for c in ALPHABET)
            groups[key].append(word)
        return list(groups.values())
                