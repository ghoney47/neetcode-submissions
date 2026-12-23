class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0]) # sorting by first argument 
        res = []
        for i in range(len(intervals)):
            curr = intervals[i]
            
            # check the last interval in the output
            # either merge with that last, or move to the next

            # res is empty or the last thing in res does not overlap
            if len(res) == 0 or res[-1][1] < curr[0]:
                res.append(curr)
            else:

                # if only one portion overlaps
                if res[-1][1] < curr[1]:
                    res[-1] = [res[-1][0], curr[1]]
                else:
                    # compelete overlap
                    continue
                       
     
        
        return res
