class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0

        # method: count the most frequent element and then calculate if k is large enough to support the window
        # window size - most freq <= k

        l = 0

        # dictionary to store counts
        counts = {}
        maxf = 0
        for r in range(len(s)):
            counts[s[r]] = 1 + counts.get(s[r], 0) # get() avoids key error and we set default otherwise
            maxf = max(maxf, counts[s[r]])

            while (r - l + 1) -  max(counts.values()) > k:
                counts[s[l]] -= 1
                l += 1
            
            res = max(res, r - l + 1)
            

        return res

