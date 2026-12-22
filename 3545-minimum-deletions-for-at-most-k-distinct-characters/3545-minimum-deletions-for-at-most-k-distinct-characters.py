from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hashSet = Counter(s)
        count = 0

        for i in range(max(0, len(hashSet) - k)):
            mini = hashSet.pop(min(hashSet, key=hashSet.get))
            count += mini

        return count
