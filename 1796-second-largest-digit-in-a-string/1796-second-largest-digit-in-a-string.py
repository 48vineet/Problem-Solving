class Solution:
    def secondHighest(self, s: str) -> int:
        n = "1234567890"
        sett = set()

        for ch in s:
            if ch in n:
                sett.add(int(ch))

        sett = sorted(sett, reverse=True)

        if len(sett) < 2:
            return -1
        else:
            return sett[1]