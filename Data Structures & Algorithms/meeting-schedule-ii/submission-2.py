"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)

        res = []

        for interval in intervals:
            if len(res)==0:
                res.append(interval.end)
            else:
                flag = False
                for i, end in enumerate(res):
                    if interval.start>=end:
                        flag=True
                        res[i] = interval.end
                        break
                if not flag:
                    res.append(interval.end)

        return len(res)