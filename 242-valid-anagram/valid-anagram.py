class Solution(object):
    def isAnagram(self, s, t):
        mpp = {}
        for ch in s:
            mpp[ch] = mpp.get(ch, 0) + 1

        
        # Now traverse t
        for ch in t:
            if len(s) != len(t):
                return False

            if ch not in mpp or mpp[ch] == 0:
                return False
            
            mpp[ch] -= 1

            
        return True
        