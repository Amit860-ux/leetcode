class Solution(object):
    def topKFrequent(self, nums, k):
        mpp = {}
        for num in nums:
            mpp[num] = mpp.get(num, 0) + 1

        
        # BUCKET SORT

        bucket = [[] for _ in range(len(nums) + 1)]

        # Put elements in bucket
        for num, freq in mpp.items():
            bucket[freq].append(num)

        # Traverse backwards to collect the k elements
        ans = []

        for i in range(len(bucket) -1, 0, -1):
            for num in bucket[i]:
                ans.append(num)

                if len(ans) == k:
                    return ans
        