class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]

        res = defaultdict(list)

        for s in strs:
            
            count = [0] * 26
            for i in s:
                count[ord(i) - ord('a')] += 1
            res[tuple(count)].append(s)

        # print(res)
        lis = []
        for i in res.values():
            lis.append(i)
        return lis
