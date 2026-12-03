class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groupAnagram = defaultdict(list)

        for word in strs:

            key = [0] * 26

            for l in word:
                key[ord(l) - ord("a")] += 1
            groupAnagram[tuple(key)].append(word)
        return [group for group in groupAnagram.values()]

        