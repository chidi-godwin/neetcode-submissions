from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counter = Counter(s)

        for letter in t:
            if not letter in counter:
                return False
            
            counter[letter] -= 1
        
        for freq in counter.values():
            if freq != 0:
                return False

        return True