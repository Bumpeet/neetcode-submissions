"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals)==0:
            return 0

        intervals.sort(key = lambda x: (x.start, x.end))
        res = [[intervals[0]]]

        for i in range(1, len(intervals)):
            left, right = intervals[i].start, intervals[i].end
            flag = False
            for mini in res:
                _, curr_right = mini[-1].start, mini[-1].end
                if left>=curr_right:
                    mini.append(intervals[i])
                    flag = True
                    break
            if not flag:
                res.append([intervals[i]])

        return len(res)

            
