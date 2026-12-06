class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)

        pre = [1]*n
        suf = [1]*n
        out = []
        for i in range(1,n):
            pre[i] = pre[i-1]*nums[i-1]

        for j in range(n-2, -1, -1):
            suf[j] = suf[j+1]*nums[j+1]

        for i in range(n):
            out.append(pre[i]*suf[i])

        return out
        