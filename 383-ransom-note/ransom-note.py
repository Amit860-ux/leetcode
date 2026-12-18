class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        # Put the characters of magazine in map
        mpp = {}
        for ch in magazine:
            mpp[ch] = mpp.get(ch, 0) + 1

        # Now traverse the ransomeNote
        for ch in ransomNote:

            # False if it does not exist in map
            if ch not in mpp or mpp[ch] == 0:
                return False

            # If exist , decrese that character frequency in map
            mpp[ch] -= 1

        return True 
        