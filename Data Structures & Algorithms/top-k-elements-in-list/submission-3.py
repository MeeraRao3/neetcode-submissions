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

        # count = defaultdict(int)

        # for i in nums:
        #     count[i] += 1

        # fre = [0]* (len(nums)+1)
        # # print(fre)
        # # print(count)
        # for i,j in count.items():
        #     # print(i,j)
        #     fre[j] = i
        # res = []

        # print(fre)
        # for i in range(len(fre)-1, 0, -1):
        #     if fre[i] != 0 :
        #         res.append(fre[i])
        #         k -=1
        #         print(k)
        #     if k == 0:
        #         break

        # return res
            






        # res = [0] * (large+1)
        # print(res)
        # for i in nums:
        #     res[i] += 1

        # print(res)
        # res2 = []
        # for i in range(len(res)):
        #     res2.append([i]*res[i])
        # print(res2)
        
        
        # res = set(res)
        # res = list(res)            

        # return res[:k]



        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        for num, cnt in count.items():
            freq[cnt].append(num)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
        