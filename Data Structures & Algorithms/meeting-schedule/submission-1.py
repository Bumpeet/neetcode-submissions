"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: (x.start, x.end))
        
        curr_right = -float("inf")
        for i in range(len(intervals)):
            left, right = intervals[i].start, intervals[i].end
            if left<curr_right:
                return False
            else:
                curr_right = right
        
        return True
        