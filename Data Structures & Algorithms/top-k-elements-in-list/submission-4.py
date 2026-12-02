class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # p = defaultdict(int)

        # for i in range(len(nums)):
        #     p[nums[i]] += 1

        # print(p)

        # large = 0

        # for i in nums:
        #     if i > large:
        #         large = i

        # # print(large)

        count = {}

        # for i in nums:
        #     count[i] += 1

        fre = [[] for i in range(len(nums)+1)]
        # print(fre)
        # print(count)
        for i in nums:
            count[i] = 1+ count.get(i, 0)
        for i,j in count.items():
            # print(i,j)
            fre[j].append(i)
        res = []

        # print(fre)
        for i in range(len(fre)-1, 0, -1):
            for j in fre[i]:
                res.append(j)
                if len(res) == k:
                    return res
            




        # count = {}
        # freq = [[] for i in range(len(nums) + 1)]

        # for num in nums:
        #     count[num] = 1 + count.get(num, 0)
        # for num, cnt in count.items():
        #     freq[cnt].append(num)

        # print(freq)

        # res = []
        # for i in range(len(freq) - 1, 0, -1):
        #     for num in freq[i]:
        #         res.append(num)
        #         if len(res) == k:
        #             return res
        