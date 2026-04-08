from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals, key=lambda x: x[0])
        current_interval = intervals[0]
        result = []
        for interval_start, interval_end in intervals[1:]:
            if current_interval[1] >= interval_start:
                current_interval = [current_interval[0], max(current_interval[1], interval_end)]
            else:
                result.append(current_interval)
                current_interval = [interval_start, interval_end]

        result.append(current_interval)
        return result