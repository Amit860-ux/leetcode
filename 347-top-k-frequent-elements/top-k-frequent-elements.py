class Solution(object):
    def topKFrequent(self, nums, k):
        mpp = {}
        for num in nums:
            mpp[num] = mpp.get(num, 0) + 1
        
        # Sort the elements by frequency
        sorted_items = sorted(
            mpp.items(), 
            key = lambda x:x[1], 
            reverse = True)

        # Extract the first k elements
        result = [item[0] for item in sorted_items[:k]]

        return result
       
        